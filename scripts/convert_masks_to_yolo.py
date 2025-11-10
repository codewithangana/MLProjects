import os
import cv2

# Input folders (your downloaded dataset)
images_dir = r"C:/ML Projects/ColorectalPolypDetection/data/CVC-ClinicDB/Original_PNG"
masks_dir = r"C:/ML Projects/ColorectalPolypDetection/data/CVC-ClinicDB/Ground Truth_PNG"

# Output folders for YOLO format
output_images = r"C:/ML Projects/ColorectalPolypDetection/data/images_all"
output_labels = r"C:/ML Projects/ColorectalPolypDetection/data/labels_all"

os.makedirs(output_images, exist_ok=True)
os.makedirs(output_labels, exist_ok=True)

for img_name in os.listdir(images_dir):
    if not img_name.endswith(".png"):
        continue

    img_path = os.path.join(images_dir, img_name)
    mask_path = os.path.join(masks_dir, img_name)

    # Read image and mask
    img = cv2.imread(img_path)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    if img is None or mask is None:
        continue

    h, w = mask.shape[:2]
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    lines = []

    for cnt in contours:
        x, y, bw, bh = cv2.boundingRect(cnt)
        x_c = (x + bw / 2) / w
        y_c = (y + bh / 2) / h
        bw /= w
        bh /= h
        lines.append(f"0 {x_c:.6f} {y_c:.6f} {bw:.6f} {bh:.6f}\n")

    # Save YOLO label
    label_name = img_name.replace(".png", ".txt")
    with open(os.path.join(output_labels, label_name), "w") as f:
        f.writelines(lines)

    # Save image as .jpg (YOLO prefers jpg or png)
    out_img_name = img_name.replace(".png", ".jpg")
    cv2.imwrite(os.path.join(output_images, out_img_name), img)

print("Conversion complete! Images and labels saved in YOLO format.")
