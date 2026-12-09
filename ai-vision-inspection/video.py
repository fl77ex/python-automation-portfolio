import argparse
import json
from pathlib import Path
import cv2
from ultralytics import YOLO

def process(source,output,weights,confidence,max_frames):
    if Path(source).resolve()==Path(output).resolve():
        raise ValueError("Input and output must differ")
    cap=cv2.VideoCapture(str(source))
    writer=None
    frames=0
    try:
        if not cap.isOpened():
            raise ValueError("Cannot open video")
        model=YOLO(weights)
        fps=cap.get(cv2.CAP_PROP_FPS) or 25
        with open(str(output)+".jsonl","w",encoding="utf-8") as log:
            while frames<max_frames:
                ok,frame=cap.read()
                if not ok:
                    break
                result=model.predict(frame,conf=confidence,verbose=False)[0]
                annotated=result.plot()
                if writer is None:
                    h,w=annotated.shape[:2]
                    writer=cv2.VideoWriter(str(output),cv2.VideoWriter_fourcc(*"mp4v"),fps,(w,h))
                    if not writer.isOpened():
                        raise OSError("Cannot create output video")
                writer.write(annotated)
                log.write(json.dumps({"frame":frames,"objects":[{"label":result.names[int(b.cls.item())],"confidence":float(b.conf.item()),"xyxy":b.xyxy[0].tolist()} for b in result.boxes]})+"\n")
                frames+=1
        if not frames:
            raise ValueError("No readable frames")
        return frames
    finally:
        cap.release()
        if writer is not None:
            writer.release()

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--weights",default="yolo11n.pt")
    p.add_argument("--confidence",type=float,default=.4)
    p.add_argument("--max-frames",type=int,default=300)
    a=p.parse_args()
    if not 0<a.confidence<=1 or a.max_frames<1:
        p.error("Invalid confidence or frame limit")
    print("Frames:",process(a.source,a.output,a.weights,a.confidence,a.max_frames))
