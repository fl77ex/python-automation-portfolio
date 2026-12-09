# AI Vision Inspection

YOLO/OpenCV object detection for images and local videos. Image mode: `python app.py image.jpg --output output`. Video mode: `python video.py input.mp4 annotated.mp4 --max-frames 300`. Produces annotated video and per-frame JSONL detections with labels, confidence and bounding boxes. Install requirements first. Pretrained weights may download on first run. Counts are detections per frame, not unique tracked objects. Custom defect detection requires training and validation. Review Ultralytics licensing before commercial deployment.
