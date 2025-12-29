import os

BASE_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset"

DATASETS = {
    "Training_Data": "training",
    "Testing_Data": "testing",
    "Validation_Data": "validation"
}


img_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

for dataset_folder, suffix in DATASETS.items():
    dataset_path = os.path.join(BASE_DIR, dataset_folder)

    if not os.path.isdir(dataset_path):
        continue

    for cls in os.listdir(dataset_path):
        # 🔑 CASE-INSENSITIVE CHECK

        cls_path = os.path.join(dataset_path, cls)
        if not os.path.isdir(cls_path):
            continue

        count = 1
        for filename in sorted(os.listdir(cls_path)):
            if filename.lower().endswith(img_extensions):
                old_path = os.path.join(cls_path, filename)

                ext = os.path.splitext(filename)[1]
                new_name = f"{cls.lower()}_{suffix}({count}){ext}"
                new_path = os.path.join(cls_path, new_name)

                os.rename(old_path, new_path)
                count += 1

print("✅ All images renamed successfully.")
