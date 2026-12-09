import argparse
import json
from pathlib import Path
import cv2
from ultralytics import YOLO

def inspect(source, output, weights, confidence):
    image = cv2.imread(str(source))
    if image is None:
        raise ValueError(f"Cannot read image: {source}")
    result = YOLO(weights).predict(image, conf=confidence, verbose=False)[0]
    detections = [
        {"label": result.names[int(box.cls.item())],
         "confidence": round(float(box.conf.item()), 4),
         "xyxy": [round(float(v), 2) for v in box.xyxy[0].tolist()]}
        for box in result.boxes
    ]
    output.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(output / "annotated.jpg"), result.plot()):
        raise OSError("Could not save annotated image")
    (output / "detections.json").write_text(json.dumps(detections, indent=2), encoding="utf-8")
    return detections

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Object detection demo")
    p.add_argument("image", type=Path)
    p.add_argument("--output", type=Path, default=Path("output"))
    p.add_argument("--weights", default="yolo11n.pt")
    p.add_argument("--confidence", type=float, default=0.4)
    a = p.parse_args()
    if not 0 < a.confidence <= 1:
        p.error("confidence must be in (0, 1]")
    print(json.dumps(inspect(a.image, a.output, a.weights, a.confidence), indent=2))
