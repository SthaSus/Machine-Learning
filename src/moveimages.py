import os
import shutil

# ==============================
# CONFIG
# ==============================
TRAIN_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset\Training_Data"
TEST_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset\Testing_Data"
VAL_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset\Validation_Data"

IMG_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

SOURCE_DIRS = [TEST_DIR, VAL_DIR]

# ==============================
# MOVE IMAGES
# ==============================
moved_count = 0

for source_root in SOURCE_DIRS:
    for cls in os.listdir(source_root):
        source_cls_path = os.path.join(source_root, cls)
        if not os.path.isdir(source_cls_path):
            continue

        target_cls_path = os.path.join(TRAIN_DIR, cls)
        os.makedirs(target_cls_path, exist_ok=True)

        for img in os.listdir(source_cls_path):
            if not img.lower().endswith(IMG_EXTENSIONS):
                continue

            src_img_path = os.path.join(source_cls_path, img)
            dst_img_path = os.path.join(target_cls_path, img)

            # Avoid overwrite
            base, ext = os.path.splitext(img)
            counter = 1
            while os.path.exists(dst_img_path):
                dst_img_path = os.path.join(
                    target_cls_path, f"{base}_{counter}{ext}"
                )
                counter += 1

            shutil.move(src_img_path, dst_img_path)
            moved_count += 1

print(f"✅ Done! Total images moved into Training_Data: {moved_count}")
