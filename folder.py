import os
import json

part_number = input("Enter Part Number: ").strip()

base_path = os.path.join("data", part_number)

folders = [
    "3d",
    "images",
    "cropped"
]

for folder in folders:
    os.makedirs(
        os.path.join(base_path, folder),
        exist_ok=True
    )

# features.json
features_path = os.path.join(
    base_path,
    "features.json"
)

with open(features_path, "w") as f:
    json.dump({}, f, indent=4)

# similar.json
similar_path = os.path.join(
    base_path,
    "similar.json"
)

with open(similar_path, "w") as f:
    json.dump([], f, indent=4)

print(f"Created structure for {part_number}")