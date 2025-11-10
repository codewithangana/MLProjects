
from ultralytics import YOLO
from PIL import Image
import io
import json

def init():
    global model
    model = YOLO("app/yolov8_best.pt")  
    print("✅ Model loaded successfully")

def run(raw_data):
    try:
        image = Image.open(io.BytesIO(raw_data)).convert("RGB")
        results = model.predict(image, conf=0.6)
        return json.loads(results[0].tojson())
    except Exception as e:
        return {"error": str(e)}
