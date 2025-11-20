import torch
import torchvision.transforms as transforms
from PIL import Image
from secure_cnn import SecureDetector
import os

print('Testing model on ACTUAL test images...\n')

detector = SecureDetector()

transform = transforms.Compose([
    transforms.Resize((299, 299)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# Test REAL images
print('=== REAL IMAGES ===')
real_dir = '/Users/sriswathinimmagadda/Desktop/Project/test_images/real/'
real_images = sorted([f for f in os.listdir(real_dir) if f.endswith('.jpg')])
real_correct = 0
for img_name in real_images:
    img_path = os.path.join(real_dir, img_name)
    img = Image.open(img_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0)
    pred, conf = detector.predict(img_tensor)
    result = "REAL" if pred == 1 else "FAKE"
    correct = "✓" if pred == 1 else "✗"
    if pred == 1:
        real_correct += 1
    print(f'{correct} {img_name:20s} → {result} ({conf*100:.1f}%)')

# Test FAKE images
print('\n=== FAKE IMAGES ===')
fake_dir = '/Users/sriswathinimmagadda/Desktop/Project/test_images/fake/'
fake_images = sorted([f for f in os.listdir(fake_dir) if f.endswith('.jpg')])
fake_correct = 0
for img_name in fake_images:
    img_path = os.path.join(fake_dir, img_name)
    img = Image.open(img_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0)
    pred, conf = detector.predict(img_tensor)
    result = "REAL" if pred == 1 else "FAKE"
    correct = "✓" if pred == 0 else "✗"
    if pred == 0:
        fake_correct += 1
    print(f'{correct} {img_name:20s} → {result} ({conf*100:.1f}%)')

print(f'\n=== ACCURACY ===')
total_correct = real_correct + fake_correct
total_images = len(real_images) + len(fake_images)
print(f'Real images: {real_correct}/{len(real_images)} correct')
print(f'Fake images: {fake_correct}/{len(fake_images)} correct')
print(f'Overall: {total_correct}/{total_images} = {100*total_correct/total_images:.1f}%')

detector.shutdown()
