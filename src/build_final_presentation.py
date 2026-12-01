"""Build the 12-slide executive presentation for the final challenge."""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "evidence"
OUT = ROOT / "docs" / "Microsoft_KM_Final_Presentation.pptx"

NAVY = RGBColor(0x17, 0x36, 0x5D)
BLUE = RGBColor(0x00, 0x78, 0xD4)
GREEN = RGBColor(0x70, 0xAD, 0x47)
ORANGE = RGBColor(0xED, 0x7D, 0x31)
GREY = RGBColor(0x44, 0x44, 0x44)
LIGHT = RGBColor(0xF2, 0xF6, 0xFA)
WHITE = RGBColor(255, 255, 255)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def add_text(slide, x, y, w, h, text, size=20, bold=False, color=GREY, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    for index, line in enumerate(text if isinstance(text, list) else [text]):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.font.name = "Aptos"
        paragraph.font.size = Pt(size)
        paragraph.font.bold = bold
        paragraph.font.color.rgb = color
        paragraph.alignment = align
        paragraph.space_after = Pt(8)
    return box


def add_title(slide, title):
    shape = slide.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(1.05))
    shape.fill.solid()
    shape.fill.fore_color.rgb = NAVY
    shape.line.fill.background()
    add_text(slide, 0.55, 0.18, 12.2, 0.7, title, 28, True, WHITE)


def add_bullets(slide, items, x=0.65, y=1.42, w=12.0, size=21):
    add_text(slide, x, y, w, 5.5, ["• " + item for item in items], size, False, GREY)


def add_image(slide, name, x, y, w, h):
    path = EV / name
    if not path.exists():
        add_text(slide, x, y, w, h, f"Missing evidence image: {name}", 16, True, ORANGE)
        return
    with Image.open(path) as image:
        width, height = image.size
    scale = min(w / width, h / height)
    iw, ih = width * scale, height * scale
    slide.shapes.add_picture(str(path), Inches(x + (w - iw) / 2), Inches(y + (h - ih) / 2), Inches(iw), Inches(ih))


# 1. Title
slide = prs.slides.add_slide(BLANK)
background = slide.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
background.fill.solid()
background.fill.fore_color.rgb = NAVY
background.line.fill.background()
add_text(slide, 0.8, 1.55, 11.7, 1.5,
         "Microsoft AI-Powered Knowledge Management System",
         38, True, WHITE)
add_text(slide, 0.82, 3.25, 11.2, 1.1,
         "Integrated classification, recommendation, chatbot and knowledge graph",
         22, False, RGBColor(0xD5, 0xE4, 0xF5))
add_text(slide, 0.82, 5.25, 11.2, 1,
         ["Gael Andrés García García", "Final project / challenge", "IT Support focus"],
         17, False, WHITE)

# 2. Objective
slide = prs.slides.add_slide(BLANK)
add_title(slide, "1. Project objective")
add_bullets(slide, [
    "Develop an integrated AI knowledge-management prototype for Microsoft IT support.",
    "Help technicians find policies, manuals, incident reports, KB articles, technical documents and project reports.",
    "Combine classification, semantic retrieval, recommendations, natural-language queries and graph exploration.",
    "Evaluate information quality, usability and organizational impact.",
])

# 3. Organization and scope
slide = prs.slides.add_slide(BLANK)
add_title(slide, "2. Organization and IT-support scope")
add_bullets(slide, [
    "Microsoft-inspired environment: Azure, Microsoft 365, Entra ID, Defender, Dynamics 365 and Windows.",
    "Frequent support scenarios: VPN, authentication, printers, email, Wi-Fi, backup, ransomware and database incidents.",
    "Knowledge types: explicit policies and procedures plus lessons learned from incident records.",
    "Corpus disclaimer: 48 synthetic documents; no real internal Microsoft records.",
], size=20)

# 4. Architecture
slide = prs.slides.add_slide(BLANK)
add_title(slide, "3. Overall system architecture")
add_text(slide, 0.6, 1.35, 12.1, 0.7,
         "Repository -> Processing components -> Integrated Streamlit interface -> Grounded outputs",
         22, True, BLUE, PP_ALIGN.CENTER)
add_bullets(slide, [
    "Repository: 48 text documents, OWL ontology and category labels.",
    "Processing: TF-IDF vectors, Logistic Regression, cosine similarity and ontology expansion.",
    "Interaction: search, seed/query recommendation, chatbot and graph.",
    "Outputs: ranked documents, classifications, evidence-grounded answers, nodes and relationships.",
], y=2.45, size=19)

# 5. Classification
slide = prs.slides.add_slide(BLANK)
add_title(slide, "4. Automated classification")
add_text(slide, 0.7, 1.35, 5.5, 1.4,
         "91.7%\nTest accuracy",
         32, True, BLUE, PP_ALIGN.CENTER)
add_text(slide, 6.7, 1.35, 5.5, 1.4,
         "93.8%\nSelected model 5-fold CV",
         32, True, GREEN, PP_ALIGN.CENTER)
add_bullets(slide, [
    "TF-IDF: English stop words, unigrams/bigrams and sublinear term frequency.",
    "Comparison: Naive Bayes 87.6% CV versus Logistic Regression 93.8% CV.",
    "Users can enter new text in the interface to see its predicted category and ranked probabilities.",
], y=3.1, size=20)

# 6. Recommendations
slide = prs.slides.add_slide(BLANK)
add_title(slide, "5. Recommendation system")
add_bullets(slide, [
    "Retrieves records with cosine similarity over shared TF-IDF representations.",
    "Ontology expansion adds related terms for VPN, slow performance, email and password cases.",
    "Session query history adds search context to subsequent recommendations.",
    "The interface displays document ID, title, category and similarity score.",
    "Three labeled queries: Precision@5 20% (3 relevant results / 15 slots); Recall@5 100%; HitRate@5 100%.",
    "One relevant document is labeled per query; other results are unjudged, and empty top-5 slots count as nonrelevant.",
], size=20)

# 7. Chatbot
slide = prs.slides.add_slide(BLANK)
add_title(slide, "6. Natural-language chatbot")
add_bullets(slide, [
    "Accepts natural-language questions in an integrated chat interface.",
    "Retrieves the closest repository passages using the same TF-IDF/cosine index.",
    "Generates extractive, evidence-grounded answers without an external generative API.",
    "Shows source document IDs and categories to support verification.",
    "Handles weak matches with a no-evidence response instead of unsupported claims.",
], size=20)

# 8. Knowledge graph
slide = prs.slides.add_slide(BLANK)
add_title(slide, "7. Knowledge graph visualization")
add_bullets(slide, [
    "Interactive Plotly graph: documents, categories, topics and systems.",
    "Ontology relationships include derivedFrom, solves, describes, governs and relatedTo.",
    "Users can identify neighbors and filter category/document relationships.",
    "The graph expands the existing OWL ontology with individual support records.",
])

# 9. Evidence
slide = prs.slides.add_slide(BLANK)
add_title(slide, "8. Results and execution evidence")
add_image(slide, "confusion_matrix.png", 0.45, 1.35, 5.8, 5.5)
add_text(slide, 6.55, 1.45, 6.0, 4.8,
         [
             "Classifier test accuracy: 91.7%",
             "Search top-1 category accuracy: 92% (11/12)",
             "Recommendation Precision@5: 20%",
             "Recommendation Recall@5: 100%",
             "Recommendation HitRate@5: 100%",
             "Three queries, one labeled relevant document per query; other results are unjudged.",
             "Chatbot grounding test: 3/3 expected sources retrieved",
             "One remaining known miss: the VPN question ranks a technical document above the KB fix.",
         ],
         18, False, GREY)

# 10. Usability and impact
slide = prs.slides.add_slide(BLANK)
add_title(slide, "9. Usability and organizational impact")
add_bullets(slide, [
    "Ease of use: a sidebar provides one navigation model across all required components.",
    "Clarity: scores, categories and source IDs make results interpretable.",
    "Reuse: technicians can recover established fixes and procedures faster.",
    "Training: new staff can explore examples, incidents and manuals in context.",
    "Decision support: managers can locate project results and operational evidence.",
], size=20)

# 11. Limitations and improvements
slide = prs.slides.add_slide(BLANK)
add_title(slide, "10. Limitations and improvements")
add_bullets(slide, [
    "TF-IDF misses semantic similarity when wording differs.",
    "The 48-document synthetic corpus does not represent real organizational language.",
    "Recommendation metrics use one expected relevant document per query; other results are unjudged.",
    "Ontology expansion currently depends on a fixed lexical concept dictionary.",
    "No authentication, role-based access or document freshness filtering is implemented.",
    "Improve with embeddings/hybrid retrieval, metadata, role-based access, feedback and continuous human evaluation.",
], size=20)

# 12. Conclusions and repository
slide = prs.slides.add_slide(BLANK)
add_title(slide, "11. Conclusions and repository")
add_bullets(slide, [
    "The prototype integrates all four required components in one Streamlit interface.",
    "It provides traceable evidence for classification, retrieval and chatbot grounding.",
    "Expected impact: faster IT-resolution, improved knowledge reuse, structured training and better decision support.",
    "Repository: https://github.com/GaelGarcia0598/Microsoft-KM",
    "Live Streamlit Cloud app: https://microsoft-km-4d5kvnkghaqnhsxgjwmmzj.streamlit.app",
], size=20)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(f"Wrote {OUT}")
