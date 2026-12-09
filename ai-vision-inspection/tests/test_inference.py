import importlib.util
import json
import os
from pathlib import Path
import cv2
import numpy as np
import pytest

pytestmark = pytest.mark.skipif(os.getenv("RUN_VISION_INFERENCE") != "1", reason="Requires pretrained model weights")

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).parents[1]/(name+".py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def test_image_inference(tmp_path):
    source=tmp_path/"image.jpg"
    assert cv2.imwrite(str(source),np.zeros((320,320,3),dtype=np.uint8))
    output=tmp_path/"output"
    detections=load("app").inspect(source,output,os.getenv("YOLO_WEIGHTS","yolo11n.pt"),0.4)
    assert isinstance(detections,list)
    assert cv2.imread(str(output/"annotated.jpg")) is not None
    assert json.loads((output/"detections.json").read_text())==detections

def test_video_inference(tmp_path):
    source=tmp_path/"source.mp4"
    output=tmp_path/"output.mp4"
    writer=cv2.VideoWriter(str(source),cv2.VideoWriter_fourcc(*"mp4v"),5,(320,320))
    assert writer.isOpened()
    try:
        for _ in range(3):
            writer.write(np.zeros((320,320,3),dtype=np.uint8))
    finally:
        writer.release()
    assert load("video").process(source,output,os.getenv("YOLO_WEIGHTS","yolo11n.pt"),0.4,3)==3
    assert output.stat().st_size>0
    rows=[json.loads(line) for line in Path(str(output)+".jsonl").read_text().splitlines()]
    assert [r["frame"] for r in rows]==[0,1,2]
    cap=cv2.VideoCapture(str(output))
    try:
        assert cap.read()[0]
    finally:
        cap.release()
