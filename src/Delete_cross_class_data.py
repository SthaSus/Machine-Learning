import os
import matplotlib.pyplot as plt
from PIL import Image
import textwrap
from PIL import Image
import imagehash

DATASET_DIR = r"D:\sunway\3rd_sem\AI\final_project\dataset\Training_Data"
class_names = os.listdir(DATASET_DIR)
print("Total classes found:", len(class_names))



# trying to use ipynb code in functions here
def detect_near_duplicates(near_duplicates=[]):
    hash_dict = {}

    for cls in os.listdir(DATASET_DIR):
        cls_path = os.path.join(DATASET_DIR, cls)
        if not os.path.isdir(cls_path):
            continue

        for img_name in os.listdir(cls_path):
            img_path = os.path.join(cls_path, img_name)
            try:
                img = Image.open(img_path).convert("RGB")
                phash = imagehash.phash(img)

                if phash in hash_dict:
                    near_duplicates.append({
                        "first": hash_dict[phash],
                        "second": img_path
                    })
                else:
                    hash_dict[phash] = img_path
            except:
                continue
    return near_duplicates


def find_cross_class_duplicates(near_duplicates):
    cross_class_duplicates = []

    for pair in near_duplicates:
        cls1 = pair["first"].split(os.sep)[-2]
        cls2 = pair["second"].split(os.sep)[-2]
        if cls1 != cls2:
            cross_class_duplicates.append(pair)

    print("Cross-class near-duplicates:", len(cross_class_duplicates))



# To ask user for deletion of cross-class duplicates meaning if same image is found in different classes
def display_del_cross_class_duplicates(cross_class_duplicates, class_names=class_names):

    for i, pair in enumerate(cross_class_duplicates):  # change 5 if needed

        img1_path = pair["first"]
        img2_path = pair["second"]

        cls1 = img1_path.split(os.sep)[-2]
        cls2 = img2_path.split(os.sep)[-2]

        plt.figure(figsize=(8,4))

        # first image
        plt.subplot(1,2,1)
        plt.imshow(Image.open(img1_path))
        plt.title(f"first\nClass: {cls1}")
        plt.xlabel("\n".join(textwrap.wrap(img1_path, 40)))
        plt.axis("off")

        # Duplicate image
        plt.subplot(1,2,2)
        plt.imshow(Image.open(img2_path))
        plt.title(f"Duplicate\nClass: {cls2}")
        plt.xlabel("\n".join(textwrap.wrap(img2_path, 40)))
        plt.axis("off")

        plt.suptitle("CROSS-CLASS NEAR DUPLICATE", fontsize=11)
        plt.tight_layout()
        plt.show()
        
        cls1 = pair["first"].split(os.sep)[-2]
        cls2 = pair["second"].split(os.sep)[-2]

        print(f"{i+1}.")
        print(" First :", pair["first"])
        print("  Class   :", cls1)
        print(" Second:", pair["second"])
        print("  Class   :", cls2)
        print("-" * 50)

        del_choice = input("Do you want to delete any of these images? (y/n): ")
        if del_choice.lower() == 'y':
            try:
                print("""
                      0
                      1: To delete first image
                      2: To delete second image
                      3: To delete both images

                """)
                del_name = input(f"Enter your choice (0/1/2/3): ")
                if del_name == '1':
                    os.remove(pair["first"])
                    print(f"Deleted: {pair['first']}")
                elif del_name == '2':
                    os.remove(pair["second"])
                    print(f"Deleted: {pair['second']}")
                elif del_name == '3':
                    os.remove(pair["first"])
                    os.remove(pair["second"])
                    print(f"Deleted: {pair['first']} and {pair['second']}")
                else:
                    print("No deletion performed.")
            except Exception as e:
                print(f"Error deleting files: {e}")



def find_image_by_path(base_dir, relative_path):
    """
    base_dir: root dataset directory
    relative_path: e.g. 'cat/image_001.jpg'
    """
    full_path = os.path.join(base_dir, relative_path)

    if os.path.isfile(full_path):
        print("✅ Image found:")
        print(full_path)
        return full_path
    else:
        print("❌ Image not found:")
        print(full_path)
        return None

def delete_one_duplicate(image_path):
    """
    Deletes the image at the given path.
    """
    try:
        if os.path.isfile(image_path):
            os.remove(image_path)
            print(f"Deleted: {image_path}")
        else:
            print(f"File not found: {image_path}")
    except Exception as e:
        print(f"Error deleting file: {e}")