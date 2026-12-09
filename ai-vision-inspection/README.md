# AI Vision Inspection

YOLO/OpenCV object detection for images and local videos. Image mode: `python app.py image.jpg --output output`. Video mode: `python video.py input.mp4 annotated.mp4 --max-frames 300`. Produces annotated video and per-frame JSONL detections with labels, confidence and bounding boxes. Install requirements first. Pretrained weights may download on first run. Counts are detections per frame, not unique tracked objects. Custom defect detection requires training and validation. Review Ultralytics licensing before commercial deployment.

## Vision Studio web interface

From this directory run `pip install -r requirements.txt` then `uvicorn web:app`. Open http://localhost:8000. Upload an image, adjust confidence, inspect class counts and download annotated JPEG or JSON. Alternatively run `docker build -t vision-studio .` then `docker run --rm -p 127.0.0.1:8000:8000 vision-studio`. First inference may download weights. The web UI also accepts MP4 video (20 MB, up to 300 frames, maximum 2.07 megapixels per frame) and downloads a ZIP with annotated video and tracking JSON. Track IDs are estimates, not guaranteed unique real-world identities. Local trusted use; no authentication or public deployment.
