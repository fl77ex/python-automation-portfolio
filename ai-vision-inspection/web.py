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
