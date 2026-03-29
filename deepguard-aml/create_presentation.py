from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()

    # --- Slide 1: Title Slide ---
    slide_layout = prs.slide_layouts[0] # Title Slide
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "DeepGuard AML"
    subtitle.text = "Advanced Mule Account Detection System\nIOB Cybernova 2026"

    # --- Slide 2: Problem Statement ---
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Problem Statement: Mule Accounts"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Money Mules are intermediaries used by criminals to launder stolen funds."
    p = text_frame.add_paragraph()
    p.text = "Challenges in Detection:"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "High volume of transactions makes manual review impossible."
    p.level = 2
    p = text_frame.add_paragraph()
    p.text = "Mules often mimic legitimate customer behavior."
    p.level = 2
    p = text_frame.add_paragraph()
    p.text = "Traditional rule-based systems generate high false positives."
    p.level = 2

    # --- Slide 3: Solution Overview ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Solution: DeepGuard AML"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "An AI-powered system designed to detect and block mule accounts in real-time."
    p = text_frame.add_paragraph()
    p.text = "Core Components:"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Machine Learning (Gradient Boosting) for behavioral analysis."
    p.level = 2
    p = text_frame.add_paragraph()
    p.text = "Graph Theory for visualizing transaction networks."
    p.level = 2
    p = text_frame.add_paragraph()
    p.text = "Interactive Dashboard for investigators."
    p.level = 2

    # --- Slide 4: Key Features ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Key Features"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Real-time Risk Scoring"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Assigns a risk score (0-100) to every account based on velocity, retention, and device usage."
    p.level = 1

    p = text_frame.add_paragraph()
    p.text = "Transaction Graph Visualization"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Visualizes fund flow between accounts to identify money laundering rings."
    p.level = 1

    p = text_frame.add_paragraph()
    p.text = "Review & Action Workflow"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Investigators can Block, Review, or Clear accounts directly from the dashboard."
    p.level = 1

    # --- Slide 5: Technology Stack ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Technology Stack"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Backend: Python, Flask"
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Machine Learning: Scikit-learn, NumPy"
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Frontend: HTML5, CSS3, JavaScript"
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Visualization: D3.js (Force-directed graph)"
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Deployment: Ready for cloud deployment"
    p.level = 0

    # --- Slide 6: Future Roadmap ---
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Future Roadmap"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Phase 1 (Complete): Prototype with synthetic data & ML model."
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Phase 2: Integration with live banking transaction APIs."
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Phase 3: Deep Learning (GNN) for enhanced pattern recognition."
    p.level = 0
    p = text_frame.add_paragraph()
    p.text = "Phase 4: Automated STR (Suspicious Transaction Report) filing."
    p.level = 0

    # --- Slide 7: Conclusion ---
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Thank You"
    subtitle = slide.placeholders[1]
    subtitle.text = "Questions?\nProject Team: DeepGuard AML"

    # Save
    prs.save('DeepGuard_AML_Presentation.pptx')
    print("Presentation saved successfully as DeepGuard_AML_Presentation.pptx")

if __name__ == "__main__":
    create_presentation()
