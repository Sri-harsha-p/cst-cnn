import os

DATA_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\data"

renamed = 0

for part_number in os.listdir(DATA_DIR):
    part_dir = os.path.join(DATA_DIR, part_number)

    if not os.path.isdir(part_dir):
        continue

    glb_dir = os.path.join(part_dir, "3d")

    if not os.path.isdir(glb_dir):
        continue

    old_file = os.path.join(glb_dir, "Untitled.glb")
    new_file = os.path.join(glb_dir, f"{part_number}.glb")

    if os.path.exists(old_file):
        if os.path.exists(new_file):
            print(f"SKIP (already exists): {new_file}")
            continue

        os.rename(old_file, new_file)
        print(f"RENAMED: {old_file} -> {new_file}")
        renamed += 1

print(f"\nDone. Renamed {renamed} file(s).")



import os
import shutil

DATA_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\data"
MODELS_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\frontend\public\models"

os.makedirs(MODELS_DIR, exist_ok=True)

copied = 0

for part_number in os.listdir(DATA_DIR):
    part_dir = os.path.join(DATA_DIR, part_number)

    if not os.path.isdir(part_dir):
        continue

    glb_file = os.path.join(part_dir, "3d", f"{part_number}.glb")

    if not os.path.exists(glb_file):
        continue

    dest_file = os.path.join(MODELS_DIR, f"{part_number}.glb")

    shutil.copy2(glb_file, dest_file)

    print(f"COPIED: {part_number}.glb")
    copied += 1

print(f"\nDone. Copied {copied} GLB file(s).")