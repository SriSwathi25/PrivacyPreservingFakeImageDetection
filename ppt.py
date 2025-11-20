from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Privacy-Preserving Deepfake Detection"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(0, 51, 102)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.7), Inches(8), Inches(1.5))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Using Secure Multi-Party Computation\nand Secret Sharing"
    for para in subtitle_frame.paragraphs:
        para.font.size = Pt(24)
        para.alignment = PP_ALIGN.CENTER
    
    # Author
    author_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.5))
    author_frame = author_box.text_frame
    author_frame.text = "Sri Swathi Nimmagadda | Montclair State University"
    author_para = author_frame.paragraphs[0]
    author_para.font.size = Pt(18)
    author_para.alignment = PP_ALIGN.CENTER
    
    # Date
    date_box = slide.shapes.add_textbox(Inches(1), Inches(6.2), Inches(8), Inches(0.5))
    date_frame = date_box.text_frame
    date_frame.text = "December 2025"
    date_para = date_frame.paragraphs[0]
    date_para.font.size = Pt(16)
    date_para.alignment = PP_ALIGN.CENTER
    date_para.font.color.rgb = RGBColor(100, 100, 100)
    
    # ==============================================================
    # Slide 2: Problem Statement
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Problem Statement"
    
    content = slide.placeholders[1].text_frame
    content.text = "The Challenge:"
    
    p = content.add_paragraph()
    p.text = "Deepfakes threaten media authenticity and trust"
    p.level = 1
    p.font.size = Pt(20)
    
    p = content.add_paragraph()
    p.text = "Detection models require sensitive facial data"
    p.level = 1
    p.font.size = Pt(20)
    
    p = content.add_paragraph()
    p.text = "Privacy concerns prevent users from submitting images"
    p.level = 1
    p.font.size = Pt(20)
    
    p = content.add_paragraph()
    p.text = "\nOur Solution:"
    p.font.bold = True
    p.font.size = Pt(22)
    
    p = content.add_paragraph()
    p.text = "Privacy-preserving deepfake detection using secure multi-party computation"
    p.level = 1
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 102, 204)
    
    p = content.add_paragraph()
    p.text = "No single server sees the original image"
    p.level = 1
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 102, 204)
    
    # ==============================================================
    # Slide 3: Base Research Paper
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Foundation: Research Paper"
    
    content = slide.placeholders[1].text_frame
    content.text = "Base Research:"
    
    p = content.add_paragraph()
    p.text = "\"Privacy-Preserving DeepFake Face Image Detection\""
    p.level = 1
    p.font.size = Pt(18)
    p.font.italic = True
    
    p = content.add_paragraph()
    p.text = "Chen et al., Digital Signal Processing, 2023"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "\nKey Contributions:"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = content.add_paragraph()
    p.text = "Proposed SecDFDNet - secure deepfake detection network"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Uses Additive Secret Sharing (ASS) protocol"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Modified Xception architecture with CBAM attention"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Achieves 95%+ accuracy on FaceForensics++"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "\n🔗 Source code provided on GitHub (without weights)"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(200, 0, 0)
    
    # ==============================================================
    # Slide 4: Architecture Overview
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "System Architecture"
    
    content = slide.placeholders[1].text_frame
    content.clear()
    
    # Add text box with architecture diagram
    textbox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5.5))
    tf = textbox.text_frame
    tf.word_wrap = True
    
    arch_text = """
    ┌─────────────────────────────────────────────────────────┐
    │                    USER INPUT IMAGE                      │
    └────────────────────┬────────────────────────────────────┘
                         │
                         ▼
            ┌────────────────────────┐
            │   SECRET SHARING       │
            │   Image = Share1 + Share2│
            └────┬────────────────┬───┘
                 │                │
         ┌───────▼──────┐  ┌─────▼────────┐
         │  SERVER 1    │  │  SERVER 2    │
         │  (Process 1) │  │  (Process 2) │
         │              │  │              │
         │  Xception    │  │  Xception    │
         │  Model       │  │  Model       │
         │              │  │              │
         │  Result1     │  │  Result2     │
         └───────┬──────┘  └─────┬────────┘
                 │                │
                 └────────┬───────┘
                          ▼
            ┌─────────────────────────┐
            │  SECURE AGGREGATION     │
            │  Final = Result1 + Result2│
            └────────────┬────────────┘
                         │
                         ▼
                ┌────────────────┐
                │  PREDICTION    │
                │  REAL or FAKE  │
                └────────────────┘
    """
    
    p = tf.paragraphs[0]
    p.text = arch_text
    p.font.name = 'Courier New'
    p.font.size = Pt(11)
    
    # ==============================================================
    # Slide 5: Xception Model Details
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture: Xception"
    
    content = slide.placeholders[1].text_frame
    content.text = "Why Xception?"
    
    p = content.add_paragraph()
    p.text = "State-of-the-art for deepfake detection"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Depthwise separable convolutions"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "22M parameters, 299×299 input"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "\nPaper's Enhancements:"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = content.add_paragraph()
    p.text = "CBAM attention mechanism (Channel + Spatial)"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Multi-scale feature aggregation"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "Custom classifier head (3224 → 2048 → 2)"
    p.level = 1
    p.font.size = Pt(18)
    
    p = content.add_paragraph()
    p.text = "\nInput: RGB face image (256×256)"
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Output: [FAKE_score, REAL_score]"
    p.font.size = Pt(16)
    
    # ==============================================================
    # Slide 6: Secret Sharing Mechanism
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Additive Secret Sharing (ASS)"
    
    content = slide.placeholders[1].text_frame
    content.text = "Core Privacy Mechanism:"
    
    p = content.add_paragraph()
    p.text = "\nMathematical Foundation:"
    p.font.bold = True
    p.font.size = Pt(20)
    
    # Add textbox for equations
    textbox = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(7), Inches(4))
    tf = textbox.text_frame
    
    p = tf.paragraphs[0]
    p.text = "1. Split image: I = I₁ + I₂"
    p.font.size = Pt(18)
    
    p = tf.add_paragraph()
    p.text = "   Where: I₁ = random noise"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "          I₂ = I - I₁"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n2. Process separately:"
    p.font.size = Pt(18)
    p.font.bold = True
    
    p = tf.add_paragraph()
    p.text = "   Server1: R₁ = Model(I₁)"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "   Server2: R₂ = Model(I₂)"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n3. Combine results:"
    p.font.size = Pt(18)
    p.font.bold = True
    
    p = tf.add_paragraph()
    p.text = "   Final = R₁ + R₂"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\n✓ Neither server sees original image!"
    p.font.size = Pt(18)
    p.font.color.rgb = RGBColor(0, 153, 0)
    p.font.bold = True
    
    # ==============================================================
    # Slide 7: Implementation Challenges
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Implementation Challenges"
    
    content = slide.placeholders[1].text_frame
    content.text = "Obstacles Encountered:"
    
    p = content.add_paragraph()
    p.text = "\n1. Missing Pretrained Weights ❌"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(200, 0, 0)
    
    p = content.add_paragraph()
    p.text = "Paper's GitHub provided architecture but NO trained model"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Attempted to load external Xception weights - incompatible"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "\n2. Architecture Mismatch ❌"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(200, 0, 0)
    
    p = content.add_paragraph()
    p.text = "Downloaded model: standard Xception"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Paper's model: Xception + CBAM + aggregation"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Different layer names, different parameters"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "\n3. Training Data Unavailable ❌"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(200, 0, 0)
    
    p = content.add_paragraph()
    p.text = "FaceForensics++ dataset requires extensive processing"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Training from scratch: 48+ hours on GPU"
    p.level = 1
    p.font.size = Pt(16)
    
    # ==============================================================
    # Slide 8: My Solution
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "My Implementation Solution"
    
    content = slide.placeholders[1].text_frame
    content.text = "Approach Taken:"
    
    p = content.add_paragraph()
    p.text = "\n1. Model Selection ✓"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    p = content.add_paragraph()
    p.text = "Used pretrained Xception-based model from Kaggle"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Trained on deepfake datasets (model_v3.pth)"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "\n2. Secure Computation Implementation ✓"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    p = content.add_paragraph()
    p.text = "Python multiprocessing to simulate 2 servers"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Process 1 & Process 2 run independently"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Queue-based communication for shares"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "\n3. UI Development ✓"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    p = content.add_paragraph()
    p.text = "Gradio web interface for easy demonstration"
    p.level = 1
    p.font.size = Pt(16)
    
    p = content.add_paragraph()
    p.text = "Real-time prediction with confidence scores"
    p.level = 1
    p.font.size = Pt(16)
    
    # ==============================================================
    # Slide 9: Technical Details & Results
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Technical Implementation & Results"
    
    textbox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5.5))
    tf = textbox.text_frame
    
    p = tf.paragraphs[0]
    p.text = "Technology Stack:"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = tf.add_paragraph()
    p.text = "• PyTorch 2.0 + torchvision"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "• Python multiprocessing (spawn method)"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "• Gradio 4.0 for UI"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "• Queue-based inter-process communication"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nPerformance Metrics:"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = tf.add_paragraph()
    p.text = "• Overall Accuracy: ~70%"
    p.font.size = Pt(18)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "• Real Image Detection: 66.7%"
    p.font.size = Pt(16)
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "• Fake Image Detection: 73.3%"
    p.font.size = Pt(16)
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "• Processing Time: ~2-3 seconds per image"
    p.font.size = Pt(16)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "\nKey Achievement:"
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(0, 102, 204)
    
    p = tf.add_paragraph()
    p.text = "✓ Successfully demonstrated privacy-preserving computation"
    p.font.size = Pt(18)
    p.level = 1
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    p = tf.add_paragraph()
    p.text = "✓ Two-server architecture working correctly"
    p.font.size = Pt(18)
    p.level = 1
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    p = tf.add_paragraph()
    p.text = "✓ No single process sees original image"
    p.font.size = Pt(18)
    p.level = 1
    p.font.color.rgb = RGBColor(0, 153, 0)
    
    # ==============================================================
    # Slide 10: Conclusion & References
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusion & Future Work"
    
    textbox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(2))
    tf = textbox.text_frame
    
    p = tf.paragraphs[0]
    p.text = "What Was Achieved:"
    p.font.bold = True
    p.font.size = Pt(18)
    
    p = tf.add_paragraph()
    p.text = "✓ Implemented privacy-preserving deepfake detection system"
    p.font.size = Pt(15)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "✓ Demonstrated secure multi-party computation concept"
    p.font.size = Pt(15)
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "✓ Built functional UI for real-time inference"
    p.font.size = Pt(15)
    p.level = 1
    
    # References section
    textbox2 = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(3.2))
    tf2 = textbox2.text_frame
    
    p = tf2.paragraphs[0]
    p.text = "References:"
    p.font.bold = True
    p.font.size = Pt(18)
    
    p = tf2.add_paragraph()
    p.text = "1. Original Paper Source Code:"
    p.font.size = Pt(14)
    p.font.bold = True
    
    p = tf2.add_paragraph()
    p.text = "   github.com/imagecbj/Privacy-Preserving-DeepFake-Face-Image-Detection"
    p.font.size = Pt(12)
    p.font.name = 'Courier New'
    
    p = tf2.add_paragraph()
    p.text = "\n2. My Implementation:"
    p.font.size = Pt(14)
    p.font.bold = True
    
    p = tf2.add_paragraph()
    p.text = "   [Your GitHub Repository Link]"
    p.font.size = Pt(12)
    p.font.name = 'Courier New'
    
    p = tf2.add_paragraph()
    p.text = "\n3. Model Source:"
    p.font.size = Pt(14)
    p.font.bold = True
    
    p = tf2.add_paragraph()
    p.text = "   kaggle.com/datasets/khoongweihao/deepfake-xception-trained-model"
    p.font.size = Pt(12)
    p.font.name = 'Courier New'
    
    p = tf2.add_paragraph()
    p.text = "\nFuture Improvements: Fine-tune on modern datasets, Implement full MPC protocols, Deploy as web service"
    p.font.size = Pt(13)
    p.font.italic = True
    
    # Save
    prs.save('Privacy_Preserving_Deepfake_Detection.pptx')
    print("✓ Presentation created: Privacy_Preserving_Deepfake_Detection.pptx")

if __name__ == '__main__':
    create_presentation()