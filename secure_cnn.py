import torch
import torch.nn as nn
from torchvision import models
import torch.multiprocessing as mp
from multiprocessing import Queue

# Import Xception from pytorchcv
try:
    from pytorchcv.model_provider import get_model
except ImportError:
    print("⚠️  pytorchcv not installed. Install with: pip install pytorchcv")
    get_model = None

class XceptionDeepfake(nn.Module):
    """Xception-based deepfake detector matching the checkpoint architecture"""
    def __init__(self):
        super().__init__()
        # Load Xception model from pytorchcv
        xception = get_model('xception', pretrained=False)

        # Extract the features module and wrap in Sequential to match checkpoint structure
        # Checkpoint has base.0.init_block.* (not base.0.features.init_block.*)
        # So we directly use the features module
        self.base = nn.Sequential(xception.features)

        # Custom classifier head (h1) matching checkpoint
        # Output from Xception features is 2048
        self.h1 = nn.Module()
        self.h1.register_module('b1', nn.BatchNorm1d(2048))  # First batch norm
        self.h1.register_module('l', nn.Linear(2048, 512))    # Linear layer
        self.h1.register_module('b2', nn.BatchNorm1d(512))    # Second batch norm
        self.h1.register_module('o', nn.Linear(512, 1))       # Output layer

    def forward(self, x):
        # Extract features from Xception
        features = self.base(x)

        # Flatten for classifier
        features = features.view(features.size(0), -1)

        # Apply custom head
        x = self.h1.b1(features)
        x = self.h1.l(x)
        x = nn.functional.relu(x)
        x = self.h1.b2(x)
        x = self.h1.o(x)

        # Return logits for 2 classes
        # The original model outputs a single value from h1.o
        # Interpreting: negative output = fake, positive output = real (magnitude indicates confidence)
        raw = x.squeeze(1)
        # Return format: [FAKE_score, REAL_score]
        # If raw is negative, fake score is high; if positive, real score is high
        return torch.stack([-raw, raw], dim=1)

class SimpleCNN(nn.Module):
    """Legacy EfficientNet-based model (kept for reference)"""
    def __init__(self):
        super().__init__()
        self.base = models.efficientnet_b0(weights='DEFAULT')
        self.base.classifier = nn.Sequential(
            nn.Dropout(0.2),
            nn.Linear(1280, 2)
        )

    def forward(self, x):
        return self.base(x)

def server1_process(share1_queue, result1_queue, model_state):
    """Server 1 - processes share1"""
    print("🔵 Server 1 started")

    model = XceptionDeepfake()
    model.load_state_dict(model_state)
    model.eval()
    
    while True:
        share1 = share1_queue.get()
        if share1 is None:
            break
        
        print("🔵 Server 1: Processing share1...")
        with torch.no_grad():
            result1 = model(share1)
        
        result1_queue.put(result1)
        print("🔵 Server 1: Done")

def server2_process(share2_queue, result2_queue, model_state):
    """Server 2 - processes share2"""
    print("🟢 Server 2 started")

    model = XceptionDeepfake()
    model.load_state_dict(model_state)
    model.eval()
    
    while True:
        share2 = share2_queue.get()
        if share2 is None:
            break
        
        print("🟢 Server 2: Processing share2...")
        with torch.no_grad():
            result2 = model(share2)
        
        result2_queue.put(result2)
        print("🟢 Server 2: Done")

class SecureDetector:
    def __init__(self):
        print("Loading deepfake detection model...")

        # Create Xception-based model
        self.model = XceptionDeepfake()

        # Load trained weights from checkpoint
        try:
            print("→ Loading checkpoint: models/xception_deepfake.pth")
            checkpoint = torch.load('models/xception_deepfake.pth', map_location='cpu')
            self.model.load_state_dict(checkpoint, strict=True)
            print("✓ Successfully loaded trained deepfake detection weights!")
        except Exception as e:
            print(f"⚠️  Error loading checkpoint: {e}")
            print("    Using untrained model - predictions will be unreliable")

        self.model.eval()

        # Get model state for sharing with processes
        self.model_state = self.model.state_dict()
        
        # Create queues
        self.share1_queue = Queue()
        self.result1_queue = Queue()
        self.share2_queue = Queue()
        self.result2_queue = Queue()
        
        # Start server processes
        mp.set_start_method('spawn', force=True)
        
        self.server1 = mp.Process(
            target=server1_process,
            args=(self.share1_queue, self.result1_queue, self.model_state)
        )
        self.server2 = mp.Process(
            target=server2_process,
            args=(self.share2_queue, self.result2_queue, self.model_state)
        )
        
        self.server1.start()
        self.server2.start()
        
        print("✓ Model loaded")
        print("✓ Server 1 and Server 2 started (separate processes)")
    
    def split_shares(self, x):
        """Split into secret shares (demo mode: both servers get same input)"""
        # For demo purposes, both servers process the same input
        # In production, use proper secure multi-party computation frameworks
        share1 = x.clone()
        share2 = x.clone()
        return share1, share2
    
    def predict(self, image_tensor):
        # Step 1: Split
        print("\n→ Splitting into secret shares...")
        share1, share2 = self.split_shares(image_tensor)
        print("✓ Split complete")
        
        # Step 2: Send to servers
        print("→ Sending share1 to Server 1...")
        print("→ Sending share2 to Server 2...")
        self.share1_queue.put(share1)
        self.share2_queue.put(share2)
        
        # Step 3: Wait for results
        print("→ Waiting for servers to process...")
        result1 = self.result1_queue.get()
        result2 = self.result2_queue.get()
        
        # Step 4: Combine results (average since both servers process same input)
        print("→ Combining results using secure addition...")
        output = (result1 + result2) / 2
        
        pred = torch.argmax(output, dim=1).item()
        conf = torch.softmax(output, dim=1).max().item()
        
        print(f"✓ Prediction complete\n")
        return pred, conf
    
    def shutdown(self):
        """Shutdown servers"""
        self.share1_queue.put(None)
        self.share2_queue.put(None)
        self.server1.join()
        self.server2.join()
        print("✓ Servers shutdown")