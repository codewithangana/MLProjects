import cv2
import os
from glob import glob

folder = r"data/CVC-ClinicDB/Original"
images = glob(os.path.join(folder, "*.png"))  # adjust extension if needed

for img_path in images:
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    cv2.imwrite(img_path, rgb)

print("All images converted to RGB.")
