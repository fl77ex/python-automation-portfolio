import base64
import os
from functools import lru_cache
from pathlib import Path
from threading import Lock
from collections import Counter
import cv2
import numpy as np
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from ultralytics import YOLO

app=FastAPI(title="AI Vision Studio")
lock=Lock()

@lru_cache(maxsize=1)
def model():
    return YOLO(os.getenv("YOLO_WEIGHTS","yolo11n.pt"))

def infer(data,confidence):
    image=cv2.imdecode(np.frombuffer(data,dtype=np.uint8),cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(422,"Invalid image")
    if image.shape[0]*image.shape[1]>16000000:
        raise HTTPException(413,"Image exceeds 16 megapixels")
    with lock:
        result=model().predict(image,conf=confidence,verbose=False)[0]
        detections=[{"label":result.names[int(b.cls.item())],"confidence":round(float(b.conf.item()),4),"xyxy":[round(float(v),2) for v in b.xyxy[0].tolist()]} for b in result.boxes]
        ok,encoded=cv2.imencode(".jpg",result.plot())
    if not ok:
        raise HTTPException(500,"Could not encode result")
    return {"detections":detections,"counts":dict(Counter(d["label"] for d in detections)),"image":base64.b64encode(encoded.tobytes()).decode("ascii")}

@app.get("/",response_class=HTMLResponse)
def home():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/detect")
def detect(file:UploadFile=File(...),confidence:float=Form(.4,ge=.05,le=.95)):
    data=file.file.read(8000001)
    if len(data)>8000000:
        raise HTTPException(413,"Maximum upload: 8 MB")
    return infer(data,confidence)

import tempfile
import json
import zipfile
from fastapi.responses import Response

@app.post("/video")
def video(file:UploadFile=File(...),confidence:float=Form(.4,ge=.05,le=.95)):
    data=file.file.read(20000001)
    if len(data)>20000000:
        raise HTTPException(413,"Maximum video upload: 20 MB")
    with tempfile.TemporaryDirectory() as folder:
        root=Path(folder)
        source=root/"input.mp4"
        source.write_bytes(data)
        cap=cv2.VideoCapture(str(source))
        writer=None
        records=[]
        tracks={}
        try:
            if not cap.isOpened():
                raise HTTPException(422,"Invalid video")
            with lock:
                tracker=YOLO(os.getenv("YOLO_WEIGHTS","yolo11n.pt"))
                for frame_index in range(300):
                    ok,frame=cap.read()
                    if not ok:
                        break
                    if frame.shape[0]*frame.shape[1]>2073600:
                        raise HTTPException(413,"Maximum frame size: 1920x1080 pixels")
                    result=tracker.track(frame,persist=True,conf=confidence,verbose=False)[0]
                    annotated=result.plot()
                    if writer is None:
                        height,width=annotated.shape[:2]
                        fps=cap.get(cv2.CAP_PROP_FPS)
                        writer=cv2.VideoWriter(str(root/"annotated.mp4"),cv2.VideoWriter_fourcc(*"mp4v"),fps if 0<fps<=120 else 25,(width,height))
                        if not writer.isOpened():
                            raise HTTPException(500,"Video encoder unavailable")
                    writer.write(annotated)
                    objects=[]
                    for b in result.boxes:
                        label=result.names[int(b.cls.item())]
                        track_id=int(b.id.item()) if b.id is not None else None
                        if track_id is not None:
                            tracks[track_id]=label
                        objects.append({"label":label,"track_id":track_id,"confidence":float(b.conf.item())})
                    records.append({"frame":frame_index,"objects":objects})
        finally:
            cap.release()
            if writer is not None:
                writer.release()
        if not records:
            raise HTTPException(422,"No readable frames")
        (root/"report.json").write_text(json.dumps({"frames":len(records),"unique_track_ids":len(tracks),"counts":dict(Counter(tracks.values())),"detections":records},indent=2))
        with zipfile.ZipFile(root/"results.zip","w",zipfile.ZIP_DEFLATED) as archive:
            for name in ("annotated.mp4","report.json"):
                archive.write(root/name,name)
        return Response((root/"results.zip").read_bytes(),media_type="application/zip",headers={"Content-Disposition":'attachment; filename="vision-results.zip"'})
