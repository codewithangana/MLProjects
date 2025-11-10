import os
import tifffile
from PIL import Image

input_folder = "data/CVC-ClinicDB/Ground Truth"
output_folder = "data/CVC-ClinicDB/Ground Truth_PNG"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".tif", ".tiff")):
        img_path = os.path.join(input_folder, filename)
        try:
            # Read using tifffile
            img = tifffile.imread(img_path)

            # Some .tiff images are grayscale (2D), others are RGB (3D)
            if img.ndim == 2:  # grayscale
                img = Image.fromarray(img).convert("RGB")
            elif img.ndim == 3:  # color
                img = Image.fromarray(img)

            out_path = os.path.join(output_folder, filename.replace(".tiff", ".png").replace(".tif", ".png"))
            img.save(out_path)
            print(f"Converted: {filename}")
        except Exception as e:
            print(f"Failed: {filename} — {e}")

print("\n All convertible TIFFs processed. Check:", output_folder)
