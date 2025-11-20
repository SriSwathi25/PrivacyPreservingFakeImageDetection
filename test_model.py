import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image

# Simple Xception architecture (compatible with downloaded weights)
class XceptionSimple(nn.Module):
    def __init__(self, num_classes=2):
        super().__init__()
        # We'll load the full pretrained model directly
        pass
    
    def forward(self, x):
        pass

# Load the model
model_path = 'models/xception_deepfake.pth'
print("Loading model...")

try:
    # Try loading directly
    checkpoint = torch.load(model_path, map_location='cpu')
    print(f"✓ Model loaded!")
    print(f"Keys in checkpoint: {checkpoint.keys()}")
    
except Exception as e:
    print(f"✗ Error: {e}")