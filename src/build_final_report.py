"""Build the final technical explanation PDF."""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "Microsoft_KM_Final_Technical_Report.pdf"


def build():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        "TitleCenter", parent=styles["Title"], alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"), fontSize=20, leading=24,
    ))
    styles.add(ParagraphStyle(
        "FigureCaption", parent=styles["Normal"], alignment=TA_CENTER,
        fontSize=8, leading=10, textColor=colors.grey,
    ))
    document = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=1.35 * cm, rightMargin=1.35 * cm,
        topMargin=1.25 * cm, bottomMargin=1.25 * cm,
        title="Microsoft AI-Powered Knowledge Management System",
    )
    story = [
        Spacer(1, 0.5 * cm),
        Paragraph("Microsoft AI-Powered Knowledge Management System", styles["TitleCenter"]),
        Paragraph("Final technical and organizational explanation", styles["Heading2"]),
        Spacer(1, 0.2 * cm),
        Paragraph("<b>Student:</b> Gael Andrés García García", styles["Normal"]),
        Paragraph("<b>Repository:</b> https://github.com/GaelGarcia0598/Microsoft-KM", styles["Normal"]),
        Spacer(1, 0.3 * cm),
        Paragraph("1. Project Objective and Organization", styles["Heading2"]),
        Paragraph(
            "The project develops an integrated knowledge-management prototype for Microsoft IT support. "
            "It focuses on recurring issues involving VPN access, authentication and password reset, "
            "printer setup, email, Wi-Fi, backup, ransomware, database incidents and SLA reporting.",
            styles["Normal"],
        ),
        Paragraph(
            "The repository contains 48 synthetic Microsoft-style support documents: 8 records for each "
            "of six categories. These documents are class examples and are not real Microsoft internal documents.",
            styles["Normal"],
        ),
        Paragraph("2. Architecture", styles["Heading2"]),
        Table(
            [
                ["Component", "Implementation", "Output"],
                ["Repository", "48 text documents and OWL ontology", "Document/category metadata"],
                ["Classification", "TF-IDF + Logistic Regression / Naive Bayes", "Category and probability"],
                ["Retrieval", "TF-IDF + cosine similarity", "Ranked documents and scores"],
                ["Recommendation", "Top-k similarity plus session query context", "Related-document list"],
                ["Chatbot", "Retrieval plus extractive sentence evidence", "Grounded answer and sources"],
                ["Knowledge graph", "NetworkX/Plotly document-concept graph", "Interactive relationships"],
                ["Interface", "Streamlit application", "Unified user workspace"],
            ],
            colWidths=[2.7 * cm, 7.2 * cm, 6.2 * cm],
            style=TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 7.5),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]),
        ),
        Paragraph("3. Components", styles["Heading2"]),
        Paragraph(
            "<b>Classification.</b> Text is vectorized using lowercasing, English stop-word removal, "
            "unigrams/bigrams and sublinear term frequency. Logistic Regression was selected over "
            "Naive Bayes using hold-out accuracy and 5-fold cross-validation. The Streamlit interface "
            "accepts new text and displays the predicted category with a ranked probability breakdown.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Recommendation and retrieval.</b> Query text is vectorized with the document TF-IDF "
            "representation and ranked by cosine similarity. Ontology expansion adds terms for concepts "
            "such as VPN, password, email, slow performance and ransomware. Recent session queries add context.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Chatbot.</b> The chatbot does not send prompts to an external generative model. "
            "It retrieves repository passages and builds a concise extractive answer containing source IDs.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Knowledge graph.</b> The graph presents documents, categories, topics, systems, departments "
            "and technicians. It includes OWL relations such as derivedFrom, solves, describes, governs "
            "and relatedTo.",
            styles["Normal"],
        ),
        PageBreak(),
        Paragraph("4. Evaluation", styles["Heading2"]),
        Paragraph(
            "<b>Classification:</b> Logistic Regression reached 91.7% test accuracy and 93.8% mean "
            "5-fold cross-validation accuracy. Naive Bayes reached 87.6% mean cross-validation accuracy.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Retrieval:</b> 11 of 12 labeled queries (92%) returned a document in the expected "
            "category as the top result. The remaining miss was the general VPN troubleshooting query.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Recommendations:</b> For three labeled VPN, printer and ransomware queries, "
            "Precision@5 is 0.200 (three relevant results across 15 result slots), Recall@5 is 1.000 "
            "(all three expected documents retrieved), and HitRate@5 is 1.000 (all three queries had "
            "a hit). Each query has only one labeled relevant document; other retrieved documents are "
            "unjudged, and missing result slots count as nonrelevant.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Chatbot:</b> Three questions for VPN certificate, printer setup and ransomware "
            "retrieved the expected grounding source in the Top-3.",
            styles["Normal"],
        ),
        Image(str(ROOT / "evidence" / "confusion_matrix.png"), width=12.5 * cm, height=10.5 * cm),
        Paragraph("Figure 1. Classifier confusion matrix.", styles["FigureCaption"]),
        PageBreak(),
        Paragraph("5. Usability, Impact and Limitations", styles["Heading2"]),
        Paragraph(
            "<b>Usability.</b> Sidebar navigation minimizes training; search scores, categories and "
            "document IDs support result interpretation; all components operate from the same repository "
            "and session history.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Organizational impact.</b> The system can shorten support investigations, reuse known "
            "fixes and incident lessons, improve onboarding and internal training, and surface project "
            "or operational evidence for decisions.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Limitations.</b> TF-IDF is lexical and may miss paraphrases or synonyms. The corpus "
            "is small and synthetic, expansion terms are manually defined, and the prototype lacks "
            "role-based access, authentication, document freshness, audit logs and continuous feedback.",
            styles["Normal"],
        ),
        Paragraph("6. Recommendations", styles["Heading2"]),
        Paragraph(
            "1. Replace or complement TF-IDF with semantic embeddings or a hybrid retriever.",
            styles["Normal"],
        ),
        Paragraph(
            "2. Add system/topic/department metadata, role-based access and fresh/stale document controls.",
            styles["Normal"],
        ),
        Paragraph(
            "3. Increase the corpus and maintain human-labeled query sets for Precision, Recall, "
            "NDCG and user satisfaction evaluation.",
            styles["Normal"],
        ),
        Paragraph(
            "4. If using a generative model, feed only authorized retrieved passages and require citations "
            "and abstention for low-confidence evidence.",
            styles["Normal"],
        ),
        Paragraph("7. Deployment and Use", styles["Heading2"]),
        Paragraph(
            "The application is in app.py and uses requirements.txt. For local use, run "
            "\"pip install -r requirements.txt\" and \"streamlit run app.py\". "
            "For Streamlit Community Cloud, select GaelGarcia0598/Microsoft-KM, use app.py as the main "
            "file and main as the deployment branch after merging this work. No public deployment URL "
            "has been confirmed.",
            styles["Normal"],
        ),
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    document.build(story)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
