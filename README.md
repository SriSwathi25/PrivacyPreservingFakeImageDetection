# Privacy-Preserving Deepfake Detection

A distributed neural network inference system for detecting deepfake images while exploring privacy-preserving machine learning techniques.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 🎯 Project Overview

This project implements a deepfake detection system using the Xception convolutional neural network architecture, deployed across two separate server processes to explore distributed inference and privacy-preserving machine learning concepts.

### Key Features

- ✅ **Distributed Architecture**: Multi-process inference system with separate server instances
- 🔐 **Privacy-Focused Design**: Explores privacy-preserving ML techniques
- 🧠 **Xception Model**: State-of-the-art CNN architecture for deepfake detection
- 🎨 **User-Friendly Interface**: Gradio web application for easy image upload
- 📊 **Comprehensive Analysis**: Detailed study of challenges in secure neural network inference

### Results

- **Overall Accuracy**: 66.7% 
- **Real Images**: 100% accuracy 
- **Fake Images**: 33% accuracy 

## 🏗️ System Architecture

```
          [User Image]
               |
               v
      [Gradio Web Interface]
               |
               v
    [SecureDetector Coordinator]
          /         \
         v           v
   [Server 1]    [Server 2]
   (Xception)    (Xception)
         |           |
         v           v
   [Result 1]    [Result 2]
          \         /
           v       v
      [Aggregation]
             |
             v
    [Final Prediction]
```

## 🔬 Technical Highlights

### The Non-Linearity Challenge

This project demonstrates a fundamental challenge in privacy-preserving neural networks: **naive secret sharing breaks neural network predictions**.

**Key Finding:**
```python
# Neural networks are non-linear, so:
model(share1) + model(share2) ≠ model(share1 + share2)

# Experimental evidence:
Normal inference:  [-2.20, 2.20]  → REAL ✓
Secret sharing:    [20.54, -20.54] → FAKE ✗ (WRONG!)
```

**Why it fails:**
- ReLU activation: `ReLU(a) + ReLU(b) ≠ ReLU(a+b)`
- Batch Normalization uses batch statistics
- Max Pooling is inherently non-linear

**Solution:** Use specialized secure multi-party computation (MPC) frameworks like CrypTen or TF Encrypted.

## 📋 Requirements

```bash
Python 3.8+
PyTorch 2.0+
torchvision
pytorchcv
Gradio
Pillow
```

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/privacy-preserving-deepfake-detection.git
cd privacy-preserving-deepfake-detection
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install torch torchvision
pip install pytorchcv
pip install gradio
pip install pillow
```

4. **Download pre-trained model:**
- Place `xception_deepfake.pth` in the `models/` directory
- (Note: Model weights not included in repository due to size)

## 💻 Usage

### Running the Web Interface

```bash
python3 app.py
```

Then open your browser to `http://localhost:7860`


