from ultralytics import YOLO

# ✅ Auto-download model (no corruption issue)
model = YOLO("yolov8n.pt")

def detect_object(image_path):
    results = model(image_path)
    return results[0]