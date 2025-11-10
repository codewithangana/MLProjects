import os
import glob
from ultralytics import YOLO

model = YOLO("runs/detect/train3/weights/best.pt")
image_dir = "data/CVC-ClinicDB/Original_PNG"
results_dir = "runs/detect/predict_stats"
os.makedirs(results_dir, exist_ok=True)

detected, undetected = 0, 0

for img_path in glob.glob(os.path.join(image_dir, "*.png")):
    results = model.predict(source=img_path, save=False, verbose=False)
    num_detections = len(results[0].boxes)
    if num_detections > 0:
        detected += 1
    else:
        undetected += 1

total = detected + undetected
print(f"Total images: {total}")
print(f"Detected polyps: {detected}")
print(f"No detections: {undetected}")
print(f"Detection Rate: {detected/total:.2%}")
