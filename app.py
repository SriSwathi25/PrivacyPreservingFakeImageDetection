import gradio as gr
from PIL import Image
import torchvision.transforms as transforms

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except:
    pass

def detect(image):
    try:
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        transform = transforms.Compose([
            transforms.Resize((299, 299)),  # Xception requires 299x299 input
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])
        
        img = transform(image).unsqueeze(0)
        pred, conf = detector.predict(img)
        
        result = "✅ REAL" if pred == 1 else "❌ FAKE"
        return f"{result} (Confidence: {conf*100:.1f}%)\n\n🔒 Privacy-Preserving Demo: TWO separate servers process data\n✨ Results combined using secure aggregation"
        
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    from secure_cnn import SecureDetector
    
    detector = SecureDetector()
    
    demo = gr.Interface(
        fn=detect,
        inputs=gr.Image(type="pil"),
        outputs=gr.Textbox(label="Result"),
        title="🔐 Privacy-Preserving DeepFake Detector",
        description="Demo: Uses TWO separate server processes for distributed inference"
    )
    
    demo.launch()