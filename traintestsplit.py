import os, shutil, random

DATA_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\data"
OUT_DIR  = r"C:\Users\sriha\OneDrive\Desktop\cnn\dataset"

if os.path.exists(OUT_DIR):
    shutil.rmtree(OUT_DIR)

random.seed(42)  # reproducible split

for part in os.listdir(DATA_DIR):
    render_folder = os.path.join(DATA_DIR, part, "images")
    if not os.path.isdir(render_folder):
        continue

    files = [
        f for f in os.listdir(render_folder)
        if "_az" in f and "_el" in f and f.endswith(".png")
    ]

    if not files:
        print(f"No renders found for {part}, skipping")
        continue

    random.shuffle(files)
    split = int(len(files) * 0.75)
    train_files = files[:split]   # 144 per part
    test_files  = files[split:]   # 48 per part

    train_class = os.path.join(OUT_DIR, "train", part)
    test_class  = os.path.join(OUT_DIR, "test", part)
    os.makedirs(train_class, exist_ok=True)
    os.makedirs(test_class, exist_ok=True)

    for f in train_files:
        shutil.copy2(os.path.join(render_folder, f), os.path.join(train_class, f))
    for f in test_files:
        shutil.copy2(os.path.join(render_folder, f), os.path.join(test_class, f))

    print(f"{part}: {len(train_files)} train / {len(test_files)} test")

print("\nSplit done")