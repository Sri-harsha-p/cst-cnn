import os
import io

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



DEVICE           = torch.device("cuda" if torch.cuda.is_available() else "cpu")
MODEL_PATH       = r"C:\Users\sriha\OneDrive\Desktop\cnn\connector_cnn_best.pth"
DATASET_TRAIN_DIR = r"C:\Users\sriha\OneDrive\Desktop\cnn\dataset\train"
IMG_SIZE         = 128



CLASS_NAMES = sorted(os.listdir(DATASET_TRAIN_DIR))
print(f"Loaded {len(CLASS_NAMES)} classes: {CLASS_NAMES}")



class ConnectorCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1),    nn.BatchNorm2d(32),  nn.ReLU(), nn.MaxPool2d(2),  # 128 -> 64
            nn.Conv2d(32, 64, 3, padding=1),   nn.BatchNorm2d(64),  nn.ReLU(), nn.MaxPool2d(2),  # 64  -> 32
            nn.Conv2d(64, 128, 3, padding=1),  nn.BatchNorm2d(128), nn.ReLU(), nn.MaxPool2d(2),  # 32  -> 16
            nn.Conv2d(128, 256, 3, padding=1), nn.BatchNorm2d(256), nn.ReLU(), nn.MaxPool2d(2),  # 16  -> 8
            nn.Conv2d(256, 512, 3, padding=1), nn.BatchNorm2d(512), nn.ReLU(), nn.MaxPool2d(2),  # 8   -> 4
        )
        self.gap = nn.AdaptiveAvgPool2d(1)  # 4 -> 1x1
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(0.5),
            nn.Linear(512, 256), nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.gap(x)
        x = self.classifier(x)
        return x


model = ConnectorCNN(len(CLASS_NAMES)).to(DEVICE)
model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
model.eval()
print(f"Model loaded — {sum(p.numel() for p in model.parameters()):,} parameters")




transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.5]*3, std=[0.5]*3),
])



@app.post("/api/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    x = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        out = model(x)
        probs = torch.softmax(out, dim=1)[0]

    top3 = torch.topk(probs, 3)

    predictions = [
        {
            "rank": i,
            "className": CLASS_NAMES[idx.item()],
            "confidence": float(prob.item()),
        }
        for i, (prob, idx) in enumerate(zip(top3.values, top3.indices), start=1)
    ]

    return {
        "predictions": predictions,
        "processingTime": 0.1,
    }



app.mount(
    "/models",
    StaticFiles(
        directory=r"C:\Users\sriha\OneDrive\Desktop\cnn\frontend\public\models"
    ),
    name="models",
)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)