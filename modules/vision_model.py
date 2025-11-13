from torchvision import models, transforms
from PIL import Image
import torch

model = models.mobilenet_v2(pretrained=True)
model.eval()
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
])

def classify_image(image_path):
    img = Image.open(image_path)
    img_t = transform(img).unsqueeze(0)
    with torch.no_grad():
        out = model(img_t)
    _, idx = torch.max(out, 1)
    return f"Predicted class ID: {idx.item()}"
