from ultralytics import YOLO

model = None

def load_model():
    global model
    if model is None:
        print("🔄 Loading YOLO model...")
        model = YOLO("models/yolov8n.pt")  # path correct hona chahiye
    return model