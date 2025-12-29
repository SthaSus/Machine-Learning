import os
import random
from PIL import Image, ImageEnhance
import imagehash

DATASET_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset\Training_Data"
IMG_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
PHASH_THRESHOLD = 5

def augment_image(img):
    if random.random() < 0.5:
        img = img.rotate(random.uniform(-15, 15))
    if random.random() < 0.5:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    if random.random() < 0.5:
        img = ImageEnhance.Brightness(img).enhance(random.uniform(0.8, 1.2))
    if random.random() < 0.5:
        img = ImageEnhance.Contrast(img).enhance(random.uniform(0.8, 1.2))
    return img


# ==============================
# STEP 1: DETECT DUPLICATES
# ==============================
hash_dict = {}
duplicates_to_augment = []
processed = 0

print("🔍 Scanning images...")

for cls in os.listdir(DATASET_DIR):
    cls_path = os.path.join(DATASET_DIR, cls)
    if not os.path.isdir(cls_path):
        continue

    print(f"📂 Processing class: {cls}")

    for img_name in os.listdir(cls_path):
        if not img_name.lower().endswith(IMG_EXTENSIONS):
            continue

        img_path = os.path.join(cls_path, img_name)
        processed += 1

        if processed % 100 == 0:
            print(f"   ➜ {processed} images scanned")

        try:
            img = Image.open(img_path).convert("RGB")
            phash = imagehash.phash(img)

            for existing_hash in hash_dict:
                if phash - existing_hash <= PHASH_THRESHOLD:
                    duplicates_to_augment.append(img_path)
                    break
            else:
                hash_dict[phash] = img_path

        except Exception as e:
            print("Error:", img_path)

print(f"✅ Scan complete. {len(duplicates_to_augment)} duplicates found.")


# ==============================
# STEP 2: AUGMENT & REPLACE
# ==============================
print("🎨 Augmenting duplicates...")

for i, dup_path in enumerate(duplicates_to_augment, 1):
    try:
        img = Image.open(dup_path).convert("RGB")
        aug_img = augment_image(img)
        aug_img.save(dup_path)

        if i % 50 == 0 or i == len(duplicates_to_augment):
            print(f"   ➜ {i}/{len(duplicates_to_augment)} replaced")

    except Exception as e:
        print("Failed:", dup_path)

print("✅ All duplicates replaced with augmented images.")
