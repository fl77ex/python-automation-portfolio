# AI Vision Inspection

Computer vision demonstration using YOLO and OpenCV. Detects common objects in an image, draws bounding boxes and exports labels, confidence scores and coordinates to JSON.

## Run
Python 3.11 recommended. Install dependencies with `pip install -r requirements.txt`, then run `python app.py your-image.jpg --output output`. Supply your own image. The default pretrained weights may download on first use; alternatively provide local weights with `--weights`.

## Business applications
Inventory counting, visual inspection prototypes and image analytics. Custom defect detection requires suitable labeled data and model validation. This demo is not a validated industrial inspection system. Review Ultralytics AGPL/enterprise licensing before commercial deployment.
