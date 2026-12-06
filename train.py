from ultralytics import YOLO

model_path = "yolo-models/yolov8n.pt"
model = YOLO(model_path)
print("Downloading YOLOv8 model...")
model = YOLO("yolov8n.pt")
model.save(model_path)