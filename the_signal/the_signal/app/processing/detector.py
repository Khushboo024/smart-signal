from processing.yolo_model import load_model

VEHICLE_CLASSES = ["car", "truck", "bus", "motorbike"]

def detect_vehicles(frame):
    model = load_model()

    results = model(frame, verbose=False)

    count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            if label in VEHICLE_CLASSES:
                count += 1

    return {"vehicles": count}