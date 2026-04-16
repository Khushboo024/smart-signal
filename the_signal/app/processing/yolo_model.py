from ultralytics import YOLO

_model = None

def get_model():
    global _model
    if _model is None:
        print("🔄 Loading YOLO model...")
        _model = YOLO("models/yolov8n.pt")
    return _model