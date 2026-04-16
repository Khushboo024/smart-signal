from processing.yolo_model import get_model

model = get_model()

def detect_vehicles(frame):
    results = model(frame, verbose=False)

    counts = {
        "car": 0,
        "truck": 0,
        "bus": 0,
        "motorbike": 0,
        "ambulance": 0
    }

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            # normalize label
            label = label.lower()

            if label == "car":
                counts["car"] += 1
            elif label == "truck":
                counts["truck"] += 1
            elif label == "bus":
                counts["bus"] += 1
            elif label == "motorbike":
                counts["motorbike"] += 1

            # ambulance detection (custom logic)
            if label in ["ambulance", "truck"]:  # adjust later with custom model
                counts["ambulance"] += 1

    return counts