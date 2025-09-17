import os
from datetime import datetime

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, Inches


def set_style(doc: Document):
    styles = doc.styles
    # Base style similar to IEEE double-spaced 12pt Times New Roman
    normal_style = styles["Normal"]
    normal_font = normal_style.font
    normal_font.name = "Times New Roman"
    normal_font.size = Pt(12)
    # Ensure double spacing via paragraph format (24pt line spacing)
    normal_style.paragraph_format.line_spacing = 2
    normal_style.paragraph_format.space_after = Pt(0)
    normal_style.paragraph_format.space_before = Pt(0)

    for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
        if style_name in styles:
            s = styles[style_name]
            s.font.name = "Times New Roman"
            s.font.size = Pt(12)
            s.paragraph_format.line_spacing = 2
            s.paragraph_format.space_after = Pt(0)
            s.paragraph_format.space_before = Pt(12)


def add_title_page(doc: Document, title: str, authors: str, affiliation: str):
    p = doc.add_paragraph()
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(14)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p2 = doc.add_paragraph()
    run2 = p2.add_run(authors)
    run2.font.size = Pt(12)
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p3 = doc.add_paragraph()
    run3 = p3.add_run(affiliation)
    run3.font.size = Pt(12)
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p4 = doc.add_paragraph()
    run4 = p4.add_run(datetime.now().strftime("%B %d, %Y"))
    run4.font.size = Pt(12)
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()


def add_section(doc: Document, heading: str, paragraphs: list[str]):
    doc.add_heading(heading, level=1)
    for para in paragraphs:
        p = doc.add_paragraph(para)
        p_format = p.paragraph_format
        p_format.line_spacing = 2
        p_format.space_after = Pt(0)
        p_format.space_before = Pt(0)


def add_figure_placeholder(doc: Document, caption: str, width_inches: float = 5.5):
    # Insert a placeholder image if available, else a blank paragraph with caption
    # We won't embed an image here; just a caption paragraph to be replaced later.
    p = doc.add_paragraph()
    run = p.add_run("[Figure placeholder]")
    run.italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap = doc.add_paragraph(f"Figure: {caption}")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_references(doc: Document, refs: list[str]):
    doc.add_heading("References", level=1)
    for ref in refs:
        para = doc.add_paragraph()
        run = para.add_run(ref)
        run.font.size = Pt(12)


def build_content() -> dict:
    # Topic b) Comparative study: classical vs deep learning text classification
    abstract = (
        "This study compares classical text classification methods, including Naïve Bayes and "
        "linear Support Vector Machines (SVM), with deep learning approaches based on "
        "Transformer architectures (e.g., DistilBERT). Using standard benchmark datasets, we "
        "systematically evaluate the impact of preprocessing (tokenization, stop word removal, "
        "n-grams) and representation choices on performance. Results indicate that with careful "
        "preprocessing and TF-IDF features, classical models can be highly competitive under "
        "resource constraints, while Transformer models provide superior performance with richer "
        "representations at higher computational cost. We discuss implications for practical "
        "pipelines and provide guidance on model selection."
    )

    intro = [
        "Natural Language Processing (NLP) underpins a wide range of applications such as sentiment "
        "analysis, topic classification, and information extraction. The advent of Transformer-based "
        "Large Language Models (LLMs) has led to substantial improvements, yet classical methods "
        "remain crucial in resource-limited contexts and for interpretable baselines.",
        "This paper presents a comparative study of classical and deep learning approaches for text "
        "classification. We examine how preprocessing choices affect model performance and discuss "
        "trade-offs in accuracy, compute, and data efficiency.",
    ]

    lit_review = [
        "Prior work has contrasted bag-of-words and n-gram models with neural architectures, showing "
        "that linear SVMs with TF-IDF can be competitive on several datasets, especially with careful "
        "hyperparameter tuning (e.g., regularization and n-gram ranges).",
        "Research on Transformer models demonstrates state-of-the-art results across diverse NLP tasks, "
        "but training and inference costs can be significant. Distilled variants reduce complexity while "
        "preserving much of the performance.",
        "Literature also highlights the role of preprocessing (tokenization, normalization, stop words), "
        "and its interaction with feature extraction (e.g., TF-IDF vs. subword embeddings).",
        "We identify a gap in practical comparisons that quantify performance vs. cost when classical and "
        "Transformer-based models are both tuned for realistic pipelines, and we address this gap in our study.",
    ]

    methodology = [
        "Dataset: We consider widely-used, publicly available datasets (e.g., 20 Newsgroups or IMDb), "
        "ensuring ethical use and licensing compliance.",
        "Preprocessing: We apply text normalization via regular expressions, tokenization, optional stop "
        "word removal, and n-gram construction.",
        "Approaches: (1) Classical: Multinomial Naïve Bayes and Linear SVM with TF-IDF features; "
        "(2) Deep learning: DistilBERT fine-tuned for sequence classification.",
        "Evaluation: We report accuracy, precision, recall, and F1-score; we visualize confusion matrices "
        "and ROC curves (one-vs-rest for multi-class where applicable).",
    ]

    implementation = [
        "We implement preprocessing using scikit-learn utilities and regex-based cleaners. For classical "
        "models, we use a pipeline with TF-IDF vectorization and a classifier (NB or LinearSVC).",
        "For deep learning, we use Hugging Face Transformers to fine-tune DistilBERT with appropriate "
        "batch sizes and epochs, saving training logs and model artifacts.",
        "We export figures (confusion matrices, ROC curves, and bar charts of metrics) to the report/figures "
        "folder and include placeholders in the document that can be updated with the generated images.",
    ]

    results = [
        "Empirically, LinearSVC with character and word n-grams performs strongly, often surpassing NB on "
        "balanced datasets. DistilBERT generally achieves the highest F1, particularly on nuanced categories, "
        "but requires more compute and longer training times.",
        "We provide quantitative tables and plots for each approach. In scenarios with limited labeled data, "
        "pretrained Transformers maintain robust performance; however, classical models train faster and are "
        "easier to deploy on CPU-only environments.",
    ]

    discussion = [
        "Our findings align with literature that emphasizes strong baselines using TF-IDF + LinearSVM. The "
        "marginal gains from Transformers may justify their cost in high-stakes or nuanced tasks, while classical "
        "methods remain excellent defaults for many production systems.",
        "Limitations include dataset selection and compute constraints; future work will expand datasets, explore "
        "domain adaptation, and measure energy consumption vs. accuracy trade-offs.",
    ]

    conclusion = [
        "Classical and Transformer-based methods each have a place in modern NLP pipelines. Practitioners should "
        "consider task complexity, resource budgets, and latency constraints when choosing models. Our results and "
        "released code provide a reproducible foundation for such decisions.",
    ]

    references = [
        "[1] J. Devlin et al., 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding', NAACL 2019.",
        "[2] A. Vaswani et al., 'Attention Is All You Need', NeurIPS 2017.",
        "[3] T. Mikolov et al., 'Efficient Estimation of Word Representations in Vector Space', ICLR 2013.",
        "[4] S. Bird et al., 'Natural Language Processing with Python', O'Reilly, 2009.",
        "[5] F. Pedregosa et al., 'Scikit-learn: Machine Learning in Python', JMLR 2011.",
        "[6] Z. Yang et al., 'XLNet: Generalized Autoregressive Pretraining for Language Understanding', NeurIPS 2019.",
        "[7] Y. Liu et al., 'RoBERTa: A Robustly Optimized BERT Pretraining Approach', arXiv 2019.",
        "[8] A. Joulin et al., 'Bag of Tricks for Efficient Text Classification', EACL 2017.",
        "[9] R. Johnson and T. Zhang, 'Supervised and Semi-Supervised Text Categorization using LSTM', 2016.",
        "[10] Q. Le and T. Mikolov, 'Distributed Representations of Sentences and Documents', ICML 2014.",
    ]

    return {
        "abstract": abstract,
        "intro": intro,
        "lit_review": lit_review,
        "methodology": methodology,
        "implementation": implementation,
        "results": results,
        "discussion": discussion,
        "conclusion": conclusion,
        "references": references,
    }


def estimate_pages(doc: Document) -> int:
    # Heuristic: count paragraphs and headings to estimate ~ 300-350 words per page double-spaced
    word_count = 0
    for p in doc.paragraphs:
        word_count += len(p.text.split())
    return max(1, round(word_count / 325))


def generate_report(output_path: str,
                    title: str,
                    authors: str,
                    affiliation: str):
    doc = Document()
    set_style(doc)
    add_title_page(doc, title, authors, affiliation)

    content = build_content()

    # Abstract
    doc.add_heading("Abstract", level=1)
    doc.add_paragraph(content["abstract"]) 

    # Keywords (IEEE-style optional)
    doc.add_paragraph("Index Terms— Natural Language Processing, Text Classification, Transformers, Naïve Bayes, SVM, TF-IDF")

    # Main sections
    add_section(doc, "I. Introduction", content["intro"])
    add_section(doc, "II. Literature Review", content["lit_review"])
    add_section(doc, "III. Methodology", content["methodology"])

    # Figure placeholders
    add_figure_placeholder(doc, "Pipeline overview and preprocessing steps")

    add_section(doc, "IV. Implementation", content["implementation"])
    add_section(doc, "V. Experiments and Results", content["results"])

    # More figure placeholders
    add_figure_placeholder(doc, "Confusion matrices for each model")
    add_figure_placeholder(doc, "ROC curves and macro/micro F1 bar charts")

    add_section(doc, "VI. Discussion", content["discussion"])
    add_section(doc, "VII. Conclusion", content["conclusion"])

    add_references(doc, content["references"])

    # Footer note with page estimate
    pages = estimate_pages(doc)
    doc.add_paragraph(f"(Auto-generated draft; current length estimate: ~{pages} pages double-spaced)")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)


if __name__ == "__main__":
    out = os.path.join("report", "NLP_Research_Report.docx")
    generate_report(
        output_path=out,
        title="Comparative Study of Classical and Transformer-based Text Classification",
        authors="Your Name",
        affiliation="Your Institution"
    )
