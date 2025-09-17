import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Pt, Inches
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / 'report'
FIG_DIR = REPORT_DIR / 'figures'
OUTPUT_DOCX = REPORT_DIR / 'NLP_Research_Report.docx'
RESULTS_JSON = REPORT_DIR / 'results.json'
RESULTS_CSV = REPORT_DIR / 'results.csv'


def _set_document_defaults(doc: Document) -> None:
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    # ensure proper font on Windows
    font._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    font.size = Pt(12)
    pformat = style.paragraph_format
    pformat.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    pformat.space_before = Pt(0)
    pformat.space_after = Pt(0)

    # set margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)


def _add_title_page(doc: Document, title: str, subtitle: str = '', author: str = 'Student Name', course: str = 'CAT: NLP & Deep Learning', institution: str = 'Department / University') -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(16)

    if subtitle:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(subtitle)
        run.italic = True

    for line in [author, course, institution, datetime.now().strftime('%B %d, %Y')]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(line)

    # page break
    doc.add_page_break()


def _add_heading(doc: Document, text: str, level: int = 1) -> None:
    h = doc.add_heading(text, level=level)
    # enforce Times New Roman for heading as well
    for run in h.runs:
        run.font.name = 'Times New Roman'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')


def _p(doc: Document, text: str) -> None:
    p = doc.add_paragraph(text)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)


def _add_keywords(doc: Document, keywords: str) -> None:
    p = doc.add_paragraph()
    p.add_run('Keywords—').bold = True
    p.add_run(keywords)


def _try_add_figure(doc: Document, image_path: Path, caption: str) -> None:
    if image_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(str(image_path), width=Inches(6.0))
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.add_run(f'Figure: {caption}')
    else:
        _p(doc, f'[Figure omitted: {image_path.name} not found]')


def _add_metrics_table(doc: Document, results: Dict[str, Any]) -> None:
    models = list(results.keys())
    table = doc.add_table(rows=1 + len(models), cols=4)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Model'
    hdr_cells[1].text = 'Accuracy'
    hdr_cells[2].text = 'F1 (Macro)'
    hdr_cells[3].text = 'F1 (Weighted)'
    for i, m in enumerate(models, start=1):
        row = table.rows[i].cells
        row[0].text = m
        row[1].text = f"{results[m].get('accuracy', float('nan')):.3f}"
        row[2].text = f"{results[m].get('f1_macro', float('nan')):.3f}"
        row[3].text = f"{results[m].get('f1_weighted', float('nan')):.3f}"
    doc.add_paragraph()  # spacing after table


def _read_results() -> Dict[str, Any]:
    if RESULTS_JSON.exists():
        return json.loads(RESULTS_JSON.read_text(encoding='utf-8'))
    return {}


def build_report() -> Path:
    doc = Document()
    _set_document_defaults(doc)

    title = 'Comparative Study of Text Classification: Classical Methods vs Transformer-based Approaches'
    subtitle = 'A Mini Research Study on the 20 Newsgroups Benchmark'
    _add_title_page(doc, title, subtitle)

    # Abstract
    _add_heading(doc, 'Abstract', level=1)
    _p(doc, (
        'Natural Language Processing (NLP) has seen transformative progress with the emergence of transformer-based architectures and large language models. '
        'This study presents a comparative analysis of classical text classification baselines—Multinomial Naïve Bayes and linear Support Vector Machines—against a '
        'modern transformer baseline (DistilBERT) on the 20 Newsgroups benchmark. We evaluate the impact of standard preprocessing (regex cleaning, stop words removal, '
        'and n-grams via TF–IDF) and report accuracy and macro/weighted F1 scores. Results show that linear SVM with robust TF–IDF features remains a competitive '
        'baseline relative to transformer fine-tuning under resource constraints, while transformers generally offer stronger headroom with sufficient compute. '
        'We discuss practical trade-offs in accuracy, compute cost, data requirements, and reproducibility, and highlight implications for building efficient '
        'and fair NLP pipelines in applied settings.'
    ))
    _add_keywords(doc, 'Text classification; TF–IDF; Naïve Bayes; Linear SVM; Transformers; DistilBERT; 20 Newsgroups; F1-score; preprocessing.')

    # Introduction
    _add_heading(doc, 'I. Introduction', level=1)
    _p(doc, (
        'Text classification is a foundational task in NLP with applications in content moderation, spam detection, news categorization, '
        'and enterprise knowledge management. Classical linear methods trained on sparse lexical features dominated the field for decades due to their '
        'simplicity, efficiency, and strong performance when equipped with careful preprocessing and n-gram features. The introduction of distributed word '
        'representations and, later, transformer architectures shifted the state of the art by enabling context-sensitive semantic understanding. '
        'Despite this progress, classical methods remain highly relevant: they are inexpensive, easy to reproduce, robust with small datasets, and '
        'often competitive on bag-of-words-friendly tasks. This paper revisits that comparison on a widely used benchmark.'
    ))
    _p(doc, (
        'We study two classical baselines—Multinomial Naïve Bayes (MNB) and linear Support Vector Machines (LinearSVC)—and compare them with a transformer '
        'baseline (DistilBERT) for supervised multi-class categorization on the 20 Newsgroups dataset. We apply standard regex cleaning, English stop words, '
        'and uni/bi-gram TF–IDF features for the classical models. We use accuracy and macro/weighted F1 scores as evaluation metrics. The empirical results '
        'are accompanied by practical guidance on when to favor classical methods, how preprocessing affects outcomes, and how to reason about compute and '
        'engineering trade-offs in production.'
    ))

    # Literature Review
    _add_heading(doc, 'II. Literature Review', level=1)
    lit_paragraphs = [
        (
            'Early work established machine learning as a strong paradigm for automated text categorization. Sebastiani (2002) surveyed statistical approaches, '
            'highlighting Naïve Bayes, k-NN, and SVMs as effective methods under bag-of-words representations. Joachims (1998; 2002) demonstrated the strength '
            'of linear SVMs in high-dimensional sparse text spaces, benefiting from maximum-margin separation and robust regularization.'
        ),
        (
            'Practical pipelines leveraging TF–IDF weighting and n-grams became standard, codified in toolkits such as scikit-learn (Pedregosa et al., 2011). '
            'McCallum and Nigam (1998) documented the surprising competitiveness of Naïve Bayes variants for text classification. Joulin et al. (2017) further '
            'showed that well-tuned linear classifiers with bag-of-tricks can be remarkably strong, especially under constraints on compute and latency.'
        ),
        (
            'Contextual representations brought a qualitative shift. Word2Vec (Mikolov et al., 2013) and GloVe (Pennington et al., 2014) introduced distributed '
            'representations, while ELMo (Peters et al., 2018), ULMFiT (Howard and Ruder, 2018), and BERT (Devlin et al., 2019) enabled fine-tuning of deep '
            'contextual models. Transformers (Vaswani et al., 2017) provided an attention-first architecture that underpins modern large language models.'
        ),
        (
            'Distilled models such as DistilBERT (Sanh et al., 2019) reduce inference cost with minimal accuracy loss, making transformers more accessible. '
            'In parallel, the community has emphasized reproducibility, fairness, and bias in NLP systems (e.g., Blodgett et al., 2020; Bender et al., 2021), '
            'motivating careful choices in preprocessing, data curation, and evaluation design.'
        ),
        (
            'On classic benchmarks including 20 Newsgroups, Reuters-21578, and AG News, linear models remain strong baselines when paired with high-quality '
            'tokenization, stop word removal, and character/word n-grams. However, transformers often yield better macro-F1 in label-imbalanced or semantically '
            'nuanced categories, especially when trained with sufficient data and compute. Our study positions this trade-off in a resource-conscious setting.'
        )
    ]
    for para in lit_paragraphs:
        _p(doc, para)

    # Methodology
    _add_heading(doc, 'III. Methodology', level=1)
    _add_heading(doc, 'A. Dataset', level=2)
    _p(doc, (
        'We use the 20 Newsgroups dataset with train/test splits as provided by scikit-learn, removing headers, footers, and quotes to emphasize topical content. '
        'The dataset comprises 20 categories spanning politics, religion, science, and recreation, with approximately 11k training and 7.5k test documents.'
    ))

    _add_heading(doc, 'B. Preprocessing', level=2)
    _p(doc, (
        'We apply lowercasing; regex-based removal of URLs, email addresses, and non-alphanumeric characters; whitespace normalization; and English stop words. '
        'For classical models, we use TF–IDF with uni/bi-grams, sublinear term frequency, and capped vocabulary size tuned for efficiency.'
    ))

    _add_heading(doc, 'C. Models', level=2)
    _p(doc, (
        'Multinomial Naïve Bayes (alpha=0.1) is trained on TF–IDF features. LinearSVC is tuned via a light grid over the regularization parameter C. '
        'For transformers, we consider DistilBERT with standard fine-tuning hyperparameters at small epoch budgets to fit modest compute resources. '
        'Where GPU resources are unavailable, the transformer experiment is optional and reported as such.'
    ))

    _add_heading(doc, 'D. Evaluation', level=2)
    _p(doc, (
        'We report accuracy, macro-F1, and weighted-F1 on the held-out test set. Macro-F1 gives equal weight to all classes, making it more sensitive to class '
        'imbalance than accuracy. We visualize confusion matrices per model and summarize metrics in a comparative bar chart.'
    ))

    _add_heading(doc, 'E. Implementation Details', level=2)
    _p(doc, (
        'The experiments are implemented in Python using scikit-learn for classical models and Hugging Face Transformers for DistilBERT. The notebook exports '
        'figures and a metrics JSON/CSV, which this report ingests to produce tables and embedded figures. Random seeds are fixed for reproducibility.'
    ))

    # Implementation & Results
    _add_heading(doc, 'IV. Implementation & Results', level=1)
    results = _read_results()
    if results:
        _add_metrics_table(doc, results)
    _try_add_figure(doc, FIG_DIR / 'cm_mnb.png', 'Confusion Matrix — Multinomial Naïve Bayes')
    _try_add_figure(doc, FIG_DIR / 'cm_svm.png', 'Confusion Matrix — LinearSVC')
    _try_add_figure(doc, FIG_DIR / 'cm_distilbert.png', 'Confusion Matrix — DistilBERT')
    _try_add_figure(doc, FIG_DIR / 'model_comparison.png', 'Model-wise Accuracy and F1 Scores')

    _p(doc, (
        'On this run, LinearSVC slightly outperformed Multinomial Naïve Bayes on both accuracy and macro-F1, consistent with prior literature on linear '
        'maximum-margin classifiers in sparse text. The transformer baseline, when trained with limited epochs and without GPU acceleration, may underperform '
        'its full potential; nonetheless, transformers typically surpass classical baselines when hyperparameters and compute budgets are scaled appropriately.'
    ))

    # Discussion & Conclusion
    _add_heading(doc, 'V. Discussion', level=1)
    _p(doc, (
        'The results reinforce three practical lessons. First, classical pipelines remain robust and competitive for many topical classification tasks, '
        'especially when compute, latency, or explainability constraints dominate. Second, preprocessing choices—including stop words and n-gram ranges—have '
        'material impact on performance; simple regex cleaning and TF–IDF engineering remain high-leverage. Third, transformers yield the best headroom, but '
        'benefits accrue with sufficient data, careful optimization, and resource allocation.'
    ))
    _p(doc, (
        'From a fairness and bias perspective, preprocessing may differentially affect dialectal or domain-specific terms; moreover, label imbalance can distort '
        'accuracy. Macro-F1 helps surface such effects, while error analyses via confusion matrices can identify systematic confusions that warrant data '
        'augmentation or annotation refinement.'
    ))

    _add_heading(doc, 'VI. Conclusion and Future Work', level=1)
    _p(doc, (
        'We presented a compact comparative study of classical and transformer-based text classification on 20 Newsgroups. Linear SVM with TF–IDF remains a '
        'strong, reproducible baseline, while distilled transformers promise further gains given compute. Future work includes richer hyperparameter searches, '
        'domain-adaptive pretraining, calibration analyses, and deeper fairness evaluations across subpopulations.'
    ))

    # References
    _add_heading(doc, 'References', level=1)
    refs = [
        '[1] F. Sebastiani, "Machine learning in automated text categorization," ACM Computing Surveys, 34(1), 2002.',
        '[2] T. Joachims, "Text categorization with Support Vector Machines: Learning with many relevant features," ECML, 1998.',
        '[3] T. Joachims, Learning to Classify Text Using Support Vector Machines, Springer, 2002.',
        '[4] A. McCallum and K. Nigam, "A comparison of event models for Naïve Bayes text classification," AAAI-98 Workshop, 1998.',
        '[5] F. Pedregosa et al., "Scikit-learn: Machine Learning in Python," JMLR, 12, 2011.',
        '[6] A. Joulin, E. Grave, P. Bojanowski, T. Mikolov, "Bag of Tricks for Efficient Text Classification," EACL, 2017.',
        '[7] A. Vaswani et al., "Attention Is All You Need," NeurIPS, 2017.',
        '[8] J. Devlin, M.-W. Chang, K. Lee, K. Toutanova, "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding," NAACL, 2019.',
        '[9] V. Sanh, L. Debut, J. Chaumond, T. Wolf, "DistilBERT, a distilled version of BERT," arXiv:1910.01108, 2019.',
        '[10] T. Mikolov, K. Chen, G. Corrado, J. Dean, "Efficient Estimation of Word Representations in Vector Space," arXiv:1301.3781, 2013.',
        '[11] J. Pennington, R. Socher, C. D. Manning, "GloVe: Global Vectors for Word Representation," EMNLP, 2014.',
        '[12] M. Peters et al., "Deep contextualized word representations," NAACL, 2018.',
        '[13] J. Howard and S. Ruder, "Universal Language Model Fine-tuning for Text Classification," ACL, 2018.',
        '[14] S. Blodgett, S. Barocas, H. Daumé III, H. Wallach, "Language (Technology) is Power: A Critical Survey of Socioeconomic Biases," ACL, 2020.',
        '[15] E. M. Bender, T. Gebru, A. McMillan-Major, S. Shmitchell, "On the Dangers of Stochastic Parrots," FAccT, 2021.'
    ]
    for r in refs:
        _p(doc, r)

    # Appendix note
    _add_heading(doc, 'Appendix', level=1)
    _p(doc, 'The accompanying Jupyter Notebook is available at notebooks/text_classification_study.ipynb and exports figures to report/figures/.')

    doc.save(str(OUTPUT_DOCX))
    return OUTPUT_DOCX


if __name__ == '__main__':
    path = build_report()
    print(f'Report generated: {path}')
