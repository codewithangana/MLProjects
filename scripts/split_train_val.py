import os, random, shutil

# Paths
images_dir = "data/images_all"   # folder where all images are stored
labels_dir = "data/labels_all"   # folder where all labels are stored
output_dir = "datasets/polyp"

train_split = 0.8  # 80% for training

# Create destination folders
for sub in ["images/train", "images/val", "labels/train", "labels/val"]:
    os.makedirs(os.path.join(output_dir, sub), exist_ok=True)

# Get all images
images = [f for f in os.listdir(images_dir) if f.endswith((".jpg", ".png"))]
random.shuffle(images)

split_idx = int(len(images) * train_split)
train_imgs = images[:split_idx]
val_imgs = images[split_idx:]

# Copy files
for imgs, split in [(train_imgs, "train"), (val_imgs, "val")]:
    for img in imgs:
        label = img.rsplit(".", 1)[0] + ".txt"
        shutil.copy(os.path.join(images_dir, img), os.path.join(output_dir, f"images/{split}", img))
        shutil.copy(os.path.join(labels_dir, label), os.path.join(output_dir, f"labels/{split}", label))

print("Dataset split completed.")
