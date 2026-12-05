"""Fixes from the proofread of the Final Papers folder (4 Dec 2026), applied after each chapter's own edits.

Text pairs are applied like c2_tense (run-level where possible). Old text is written as it reads in the finished
chapter; in Chapter 2 the product is still called "Ausculta" until save, so that spelling is tried too.
"""
import copy

from docx.oxml.ns import qn

WHY = "Proofread, 4 Dec 2026."
MEASURES = "balanced accuracy, accuracy, macro-averaged F1-score, and per-class recall"

FIXES = {
    1: [
        ("the device's recordings were compared with reference-dataset recordings and with those of a conventional "
         "stethoscope,", "the device's signal was compared with that of a conventional stethoscope,"),
        ("As researchers, we believe", "The researchers believe"),
        ("effective monitoring will involve more than simply acquiring audio recordings, since sound quality, consistent "
         "recording procedures, dependable classification, and suitable clinical interpretation will remain essential "
         "considerations.",
         "effective monitoring involves more than simply acquiring audio recordings, since sound quality, consistent "
         "recording procedures, dependable classification, and suitable clinical interpretation remain essential "
         "considerations."),
        ("a hospital ward, and a community area. Three patients were recorded at a private hospital under the "
         "supervision of an attending physician. These settings",
         "a hospital ward, and a community area. These settings"),
        ("field evaluation, and the end-user acceptance survey.",
         "field evaluation, and the end-user acceptance survey; two physicians then rated the prototype on the study's "
         "validation form on 29 and 31 August 2026."),
    ],
    2: [
        ("REVIEW OF RELATED LITERATURES AND STUDIES", "REVIEW OF RELATED LITERATURE AND STUDIES"),
        ("taken from books, journals, published theses and dissertations, and the internet.",
         "taken from journal articles, public datasets, and official reports."),
        ("the researchers focus on recent journal articles and research papers published from 2021 to 2025 that are "
         "relevant to", "the researchers focused on journal articles and research papers relevant to"),
        ("the CirCor DigiScope Phonocardiogram Dataset, described in a 2022 publication on heart murmur detection and "
         "classification, provides", "the CirCor DigiScope Phonocardiogram Dataset (Oliveira et al., 2022) provides"),
        ("as it may serve as a reference for training and evaluating", "as it served as the reference for training and evaluating"),
        ("Before a recording is analyzed, the system assesses its quality and identify recordings that may require "
         "repetition.",
         "The system can assess a recording's quality and identify recordings that may require repetition, although at "
         "145 seconds per recording the check is not yet run routinely before analysis."),
        ("Before analysis, the system assesses recording quality and flags recordings that may require repetition.",
         "The system can assess recording quality and flag recordings that may require repetition, although the check is "
         "not yet fast enough to run before every analysis."),
        ("rather than provide only a classification result", "rather than providing only a classification result"),
        ("reduces the risk of overly optimistic results and provide a clearer", "reduces the risk of overly optimistic results and provides a clearer"),
        ("the researchers must understand how", "the researchers needed to understand how"),
        ("the researchers can establish the need", "the researchers could establish the need"),
        ("the recording quality assessment process may classify recordings as", "the recording quality assessment process classifies recordings as"),
        ("model validation should include accuracy, precision, sensitivity, specificity, F1-score, and a confusion matrix",
         "model validation used " + MEASURES),
        ("including balanced accuracy, accuracy, precision, sensitivity, specificity, F1-score, and a confusion matrix.",
         "namely " + MEASURES + "."),
        ("using balanced accuracy, accuracy, precision, sensitivity, specificity, F1-score, and a confusion matrix,",
         "using " + MEASURES + ","),
        ("performance using accuracy, precision, sensitivity, specificity, F1-score, and a confusion matrix",
         "performance using " + MEASURES),
        ("Therefore, the researchers evaluated the model using appropriate reference data and recordings acquired through "
         "the prototype.",
         "Therefore, the researchers evaluated the model on reference data and ran it on recordings made with the "
         "prototype, which could not be scored because they had no reference labels."),
        ("This evaluation was meant to determine whether the approach can classify respiratory sound patterns "
         "effectively under the conditions specified in the study.", ""),
        ("The CirCor DigiScope Phonocardiogram Dataset can serve as a source of labeled audio recordings for preliminary "
         "development and testing of the device's heart sound analysis algorithm.",
         "The CirCor DigiScope Phonocardiogram Dataset served as the source of labeled recordings for developing and "
         "testing the heart sound analysis models."),
        ("By using recordings with corresponding murmur annotations, the researchers can examine whether the algorithm's "
         "outputs agree with the available reference labels.",
         "Using its murmur annotations, the researchers examined whether the models' outputs agree with the reference labels."),
        ("can also guide the study's testing procedures.", "also guided the study's testing procedures."),
        ("The researchers may separate the recordings used for algorithm development from those reserved for evaluation "
         "to reduce the risk of overestimating performance.",
         "The researchers divided the CirCor recordings by patient, keeping 189 test patients apart from those used for "
         "development, to avoid overestimating performance."),
        ("They may then calculate appropriate classification metrics and examine the types of recordings that the "
         "algorithm identifies correctly or incorrectly.",
         "They then calculated sensitivity, specificity, AUROC, and Cohen's kappa for the murmur detector and the "
         "heart-rate error for the timing model."),
        ("the physical prototype should be tested separately. Such testing may examine whether Resondi can capture heart "
         "sounds clearly, maintain consistent recording quality, and produce usable audio under the conditions specified "
         "by the research protocol. If the device includes real-time processing or a user interface, these functions may "
         "also be assessed according to the study's objectives.",
         "the physical prototype needs to be tested separately: whether Resondi captures heart sounds clearly and "
         "produces usable heart audio has not yet been measured, and the heart models have not yet been tested on "
         "Resondi heart recordings."),
        ("establish the feasibility of the system", "indicate the feasibility of the system"),
        ("The literature is organized into five major topic areas:",
         "The literature reviewed in the six themes is organized here into five major topic areas:"),
        ("and examined whether its recording-management workflow can support organized review over time.",
         "and built a recording-management workflow for organized review over time, which has not yet been evaluated "
         "with users."),
        ("to confirm or disagree with an AI prediction, modify their interpretation, or request another recording",
         "to review each AI result, record their own interpretation, approve, disapprove, or return its recommended "
         "exercises, or request another recording"),
        ("a reviewer may confirm, disagree with, or request a repeat of a recording or classification",
         "a reviewer examines the recording and its classification, records an interpretation, and approves, "
         "disapproves, or returns the recommended exercises"),
        ("who confirms or rejects it and approves exercise plans", "who confirms, modifies, or rejects it, and approves exercise plans"),
        ("such as normal, wheeze, crackle, and wheeze with crackle.",
         "such as normal (healthy), wheezing, crackles, and wheezing with crackles."),
        ("an intelligent respiratory auscultation, monitoring, and rehabilitation-support system",
         "an intelligent cardiopulmonary auscultation, monitoring, and rehabilitation-support system"),
        ("Mel-spectrograms", "mel-spectrograms"),
        ("Mel-frequency cepstral", "mel-frequency cepstral"),
    ],
    3: [
        ("Its performance was assessed with balanced accuracy, accuracy, precision, sensitivity or recall, specificity, "
         "F1-score, Cohen's kappa, and a confusion matrix,",
         "Its performance was assessed with " + MEASURES + ","),
        ("Plain accuracy, macro-averaged F1-score, per-class recall, Cohen's kappa, and the confusion matrix were reported "
         "alongside it,", "Plain accuracy, macro-averaged F1-score, and per-class recall were reported alongside it,"),
        ("using the measures named in the research design, on clean recordings and on noise-contaminated copies of the "
         "same recordings.",
         "using the measures named in the research design; the single-branch MFCC lung network was also tested on "
         "noise-contaminated copies of the same test recordings."),
    ],
    4: [
        ("ICBHI 2017 was collected from adults in Portugal and Greece,", "ICBHI 2017 was collected mostly from adults in Portugal and Greece,"),
        ("and noise even milder than the ward and community conditions measured in the field reduces the classifier to "
         "chance.", "and added noise at a signal-to-noise ratio of 20 dB was already enough to reduce the classifier to chance."),
        ("The device recorded in all three, a range that covers the conditions expected in primary care.",
         "The device recorded in all three, settings of the kind found in primary care."),
        ("The study's full report states that the three patients recorded at the private hospital also took part in the "
         "survey;",
         "According to the team's earlier field report, the three patients recorded at the private hospital also took "
         "part in the survey;"),
        ("The paired difference of 5.9 percentage points", "The paired difference of 5.9 percentage points (computed from unrounded values)"),
        ("The system has three tiers:",
         "The system has three tiers (described here for version 2.0; the evaluated field build sent recordings to the "
         "phone over Bluetooth Low Energy):"),
    ],
    5: [
        ("The null hypothesis was rejected: added noise at 20, 10, and 5 dB",
         "The null hypothesis was rejected for the single-branch MFCC network: added noise at 20, 10, and 5 dB"),
        ("(McNemar's exact test, Holm-adjusted p < .001 at every level).",
         "(McNemar's exact test, Holm-adjusted p < .001 at every level); the fusion network has not yet been tested under "
         "added noise."),
        ("The null hypothesis was rejected: added noise reduces the classifier to chance, so recordings must be checked "
         "for noise before they are classified.",
         "The null hypothesis was rejected for the single-branch MFCC network: added noise reduced it to chance, so "
         "recordings must be checked for noise before they are classified, and the fusion network now in use still "
         "needs the same test."),
        ("works across the ambient conditions found in primary care, and produced a signal about 13 dB stronger than a "
         "conventional acoustic stethoscope.",
         "recorded in all three ambient settings tested, and produced a signal about 13 dB stronger than a conventional "
         "acoustic stethoscope, an indicative margin measured without a common reference."),
        ("and that model was trained on leaked data.",
         "and that model's data were not divided by patient, so its own scores were inflated."),
        ("Evaluate the planned nine-site protocol against the seven-site protocol",
         "Evaluate a nine-site protocol, which adds a pair of sites between the shoulder blades to the seven used here, "
         "against the seven-site protocol"),
    ],
}

# American spelling, as in the rest of the chapters (titles of cited works are not touched: none contains these words).
US = [("ischaemic", "ischemic"), ("analysed", "analyzed"), ("favourably", "favorably"), ("judgement", "judgment"), ("programme", "program"),
      ("labelled", "labeled"), ("levelled", "leveled")]


# Second proofread of the Final Papers folder (4 Dec 2026), applied after FIXES.
PHYS_OLD = "Three physicians, a pulmonologist, a pediatric pulmonologist, and a pediatrician, reviewed"
PHYS_NEW = "Three physicians (a pulmonologist, a pediatric pulmonologist, and a pediatrician) reviewed"
FIXES2 = {
    1: [
        ("Through combining these functions", "By combining these functions"),
        (PHYS_OLD, PHYS_NEW),
        ("Every result is presented to a practitioner for confirmation, and exercise plans",
         "Results are sent to a practitioner for review, and exercise plans"),
    ],
    2: [
        ("This chapter presents the relevant literature and studies, local and foreign, taken from",
         "This chapter presents the relevant foreign literature and studies, taken from"),
        ("If practitioner assessments are included, the researchers should use a predefined review procedure and clearly "
         "distinguish practitioner interpretations from the AI’s predictions.",
         "Practitioner interpretations were kept separate from the AI’s predictions."),
        ("These measures would provide a more complete evaluation", "These measures provide a more complete evaluation"),
        ("whether the models' outputs agree with the reference labels", "whether the models' outputs agreed with the reference labels"),
        ("Through these procedures, the study can determine the extent to which Resondi meets its technical objectives and "
         "identify areas", "Through these procedures, the study determined the extent to which Resondi meets its technical "
         "objectives and identified areas"),
        ("Ultimately, the study must rely on measurable results", "Ultimately, the study relied on measurable results"),
        ("the performance of this particular combination must be established through testing rather than assumed from "
         "previous studies.", "the performance of this particular combination was established through testing rather "
         "than assumed from previous studies."),
        ("For these reasons, Resondi should be developed as a research prototype",
         "For these reasons, Resondi was developed as a research prototype"),
        ("Resondi's lung model investigated whether combining spectrogram, MFCC, and chroma-based representations supports",
         "The study investigated whether combining spectrogram, MFCC, and chroma-based representations in Resondi's lung "
         "model supports"),
        ("literature review, where the statements of the problem were crafted.",
         "literature review, from which the statements of the problem were drawn."),
        ("converted each recording into three representations, mel-frequency cepstral coefficients (MFCCs), a "
         "spectrogram, and a chromagram, processed",
         "converted each recording into three representations (mel-frequency cepstral coefficients [MFCCs], a "
         "spectrogram, and a chromagram), processed"),
        ("In this study, every result is sent to a practitioner, who confirms, modifies, or rejects it, and approves "
         "exercise plans", "In this study, results sent for review are examined by a practitioner, who records an "
         "interpretation and approves, disapproves, or returns the recommended exercise plans"),
    ],
    3: [
        ("Recordings made with the Resondi device were evaluated separately for recording quality and operation, because "
         "none had an independent clinician-assigned label.",
         "Recordings made with the Resondi device were evaluated separately for recording quality and operation, because "
         "none had an independent clinician-assigned label; the reference labels of the fifteen field recordings were "
         "confirmed by the reviewing physicians, not assigned independently."),
        (PHYS_OLD + " the reference sound samples", PHYS_NEW + " the reference sound samples"),
        (PHYS_OLD + " the respiratory reference samples together with the labels presented to them",
         "For the August field evaluation, three physicians (a pulmonologist, a pediatric pulmonologist, and a "
         "pediatrician) reviewed the respiratory reference samples used in that evaluation, together with the labels "
         "presented to them,"),
        ("Poor or invalid recordings were recommended for repetition rather than classified.",
         "Poor or invalid recordings were recommended for repetition rather than classified; at a mean of 145 seconds per "
         "recording, this check is too slow to run routinely in practice."),
        ("and lets a practitioner confirm, modify, or reject each result.",
         "and lets a practitioner comment on each result and approve, disapprove, or return its recommended exercises."),
        ("and how clearly it separates the classes,", "and how confident its top-class scores are,"),
        ("Twenty-five CirCor recordings were also drawn at random for",
         "Twenty-five CirCor recordings were also drawn at random, five from each of five murmur groups, for"),
        ("and facilitating conditions, with a further group of items on whether conformity with recognized medical-device "
         "standards would influence use.",
         "and facilitating conditions; items on medical-device standards were reported within facilitating conditions."),
    ],
    4: [
        ("The device recorded in all three, settings of the kind found in primary care.",
         "The device recorded in all three settings, each of a kind found in primary care."),
        ("(computed from unrounded values) (95 percent CI 1.0 to 10.3)", "(95 percent CI 1.0 to 10.3; computed from unrounded values)"),
        ("Recall was 56 percent for crackles", "In cross-validation, recall was 56 percent for crackles"),
        # (device top-class scores: now written in c4.py itself, so it follows the figure numbering)
        ("The null hypothesis was therefore rejected: classification performance differs",
         "The null hypothesis was therefore rejected for the single-branch MFCC network: classification performance differs"),
        ("analogue", "analog"),
        ("and presents every result for practitioner review", "and presents results sent for review to a practitioner"),
    ],
    5: [
        ("Resondi acquires and organizes lung recordings at seven standardized sites and heart recordings at five, "
         "recorded in all three ambient settings tested, and produced",
         "Resondi acquires and organizes lung recordings at seven standardized sites and heart recordings at five; it "
         "recorded in all three ambient settings tested and produced"),
        ("Every result goes to a practitioner, and on this evidence that arrangement is a requirement, not a precaution.",
         "Its results are meant for practitioner review, and on this evidence that review is a requirement, not a "
         "precaution."),
    ],
}


# Third proofread of the Final Papers folder (5 Dec 2026), applied after FIXES2.
FIXES3 = {
    1: [
        ("in the classification performance of the CNN-fusion model between clean and noise-contaminated cardiopulmonary "
         "sound recordings", "in the classification performance of the CNN classification model between clean and "
         "noise-contaminated lung sound recordings"),
        ("The classifier was assessed on clean and noise-contaminated recordings,",
         "The lung-sound classifier was assessed on clean and noise-contaminated recordings,"),
    ],
    2: [
        ("because no device recordings had clinician-assigned labels.",
         "because no device recordings had independently clinician-assigned labels."),
        ("and indicate whether they agree with the result, disagree with it, or require a repeat recording.",
         ", comment on them, and approve, disapprove, or return the recommended exercises."),
        ("return its recommended exercises, or request another recording when necessary.", "return its recommended exercises."),
        ("The recording is then assessed for quality before being processed by the analysis models.",
         "The recording can then be assessed for quality before being processed by the analysis models, although at 145 "
         "seconds per recording the check is not run routinely."),
        ("Refers to the continuous or repeated observation of a subject over an extended period.",
         "Refers to the repeated observation of a subject across sessions over an extended period."),
        ("the original model's random division of recordings,", "the original model's random division of overlapping audio segments,"),
        ("the mobile application organizes recordings", "the web application organizes recordings"),
        ("and from device recordings at the four valve areas and Erb's point;",
         "and from device recordings at the four valve areas and Erb's point, which were recorded but not analyzed;"),
        ("are necessary to examine how well a model recognizes each sound category.",
         "are useful for examining how well a model recognizes each sound category."),
    ],
    3: [
        ("and recordings from both were rated for clarity by three qualified healthcare professionals against "
         "predetermined criteria.",
         "and recordings from both were rated for clarity by three qualified healthcare professionals against "
         "predetermined criteria; only the ratings of the Resondi recordings are reported."),
        ("Each recording was resampled to 16 kHz mono and cut into 1-second windows, each band-limited to 100 to 3,900 Hz "
         "and levelled before its features were computed.",
         "For the lung model, each recording was resampled to 16 kHz mono and cut into 1-second windows, each band-limited "
         "to 100 to 3,900 Hz and leveled before its features were computed; for the heart models, each recording was "
         "low-pass filtered and reduced to 4 kHz, the rate of the CirCor recordings."),
        ("To establish validity, two physicians rated the prototype", "For an expert evaluation, two physicians rated the prototype"),
        ("who reviewed the procedure and consented to it.", "who reviewed and approved the procedure."),
        ("Lung sound recordings are sensitive personal information", "Sound recordings are sensitive personal information"),
    ],
    4: [
        ("that is, to chance (Table 5).", "that is, to near chance (Table 5)."),
        ("was already enough to reduce the classifier to chance.", "was already enough to reduce the classifier to near chance."),
        ("or requests further review of each recommended exercise", "or returns each recommended exercise for further review"),
        ("Three qualified healthcare professionals rated 68 percent of the recordings good",
         "Three qualified healthcare professionals rated 68 percent of the Resondi recordings good"),
        ("The analysis system resamples audio to 16 kHz mono and cuts it into 1-second windows, each band-limited to 100 to "
         "3,900 Hz and levelled before its features are computed.",
         "For the lung model, the analysis system resamples audio to 16 kHz mono and cuts it into 1-second windows, each "
         "band-limited to 100 to 3,900 Hz and leveled before its features are computed; heart recordings are instead "
         "low-pass filtered and reduced to 4 kHz before the heart-sound models compute their features."),
        ("a change of recording device alone can reduce a model to chance.",
         "a change of recording device alone can sharply reduce a model's performance."),
        ("scored three times, once per round,", "scored three times, once in each of three rounds of model development,"),
    ],
    5: [
        ("No model has been scored on labelled Resondi device recordings.",
         "No rebuilt model has been scored on independently labelled Resondi device recordings."),
        ("if their labels can be recovered", "if their reference labels can be linked to the stored recordings"),
        ("The device can be built for", "Version 2.0 of the device can be built for"),
        ("which no public dataset provides.", "since no public dataset includes Filipino patients."),
        ("added noise reduced it to chance", "added noise reduced it to near chance"),
    ],
}


def _apply_pairs(c, pairs):
    missing = []
    for old, new in pairs:
        hit = False
        for variant in (old, old.replace("Resondi", "Ausculta")):
            for p in c.paras():
                if variant not in p.text:
                    continue
                hit = True
                done = False
                for t in p._p.iter(qn("w:t")):
                    if t.text and variant in t.text:
                        t.text = t.text.replace(variant, new)
                        done = True
                if not done:
                    c._set_text(p, p.text.replace(variant, new).replace("  ", " ").strip())
                c.log.append((c.section, "Revised", variant, new, WHY))
            if hit:
                break
        if not hit:
            missing.append(old[:70])
    assert not missing, ("proofread fixes not found", missing)


def apply(c, n):
    c.sec("Proofread fixes")
    _apply_pairs(c, FIXES[n])
    _apply_pairs(c, FIXES2[n])
    _apply_pairs(c, FIXES3[n])
    c.global_sub(US, "American spelling, as in the rest of the chapters.")
    # 5 Dec 2026: fixes from the five-reviewer check, written against the finished (American-spelling) text.
    import sys as _s, os as _o
    _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "style"))
    import fixes_2026_12_05
    c.sec("Reviewer fixes")
    _apply_pairs(c, fixes_2026_12_05.CHAPTERS[n])
    if n == 1:   # the first-page header had two stray shapes from the template that crossed the text
        import copy as _copy
        sec = c.d.sections[0]
        first, main = sec.first_page_header._element, sec.header._element
        for ch in list(first):
            first.remove(ch)
        for ch in main:
            first.append(_copy.deepcopy(ch))
        c.log.append((c.section, "Revised", "first-page header with two stray shapes", "same header as the other pages", WHY))
    if n == 3:
        ps = c.paras()
        texts = [p.text.strip() for p in ps]
        # Figure 3: keep the flowchart's boxes together with their caption
        a = texts.index("Reference Cardiopulmonary Sound Collection and Validation")
        b = texts.index("Figure 3. Schematic Diagram of Procedures")
        for p in ps[a:b]:
            p.paragraph_format.keep_with_next = True
        # italic body text: the paragraph after Figure 3 and the Data Analysis items
        body_ref = next(p for p in ps if p.text.startswith("For recording quality, an evaluation sheet"))
        lo = next(i for i, x in enumerate(texts) if x.startswith("The data gathering procedures were conducted"))
        fig4 = texts.index("Figure 4. Schematic Diagram for Data Analysis Procedures")
        eth = texts.index("Ethical Considerations")
        for i in [lo] + list(range(fig4 + 1, eth)):
            for r in ps[i].runs:
                r.italic = False
        # Ethical Considerations and Human Participants: same spacing as the rest of the chapter
        for p in ps[eth + 1:]:
            if p.text.strip() and p.text.strip() not in ("Human Participants",):
                p.paragraph_format.line_spacing = body_ref.paragraph_format.line_spacing
                p.paragraph_format.line_spacing_rule = body_ref.paragraph_format.line_spacing_rule
        c.log.append((c.section, "Revised", "Figure 3 split across pages; italic body text; single-spaced ethics sections",
                      "kept together; upright; same spacing as the chapter", WHY))
    if n == 4:   # table cells (ICBHI includes children)
        assert c.global_sub([("126 adults (ICBHI)", "126 patients (ICBHI)"), ("31 adults (ICBHI)", "31 patients (ICBHI)")],
                            "ICBHI 2017 includes children as well as adults.") == 3
    if n == 2:
        # the bare DOI link after (Tzeng et al., 2025) in Theme 4
        p = c.find("The importance of recording quality and practitioner-assisted assessment")
        for h in list(p._p.iter(qn("w:hyperlink"))):
            h.getparent().remove(h)
        for t in p._p.iter(qn("w:t")):
            if t.text and "doi.org" in t.text:
                t.text = t.text.split("https://")[0].rstrip()
        c.log.append((c.section, "Removed", "https://doi.org/10.2196/67239 (bare link in the text)", "", WHY))
        # "Resondi" sorts before "Respiratory Sound Classification"
        res = c.find("Resondi –") if any(p.text.startswith("Resondi –") for p in c.paras()) else c.find("Ausculta –")
        rsc = c.find("Respiratory Sound Classification –")
        rsc._p.addprevious(res._p)
        c.log.append((c.section, "Moved", "Resondi (definition)", "before Respiratory Sound Classification", WHY))
    if n == 3:
        for p in c.paras():
            for t in p._p.iter(qn("w:t")):
                if t.text and "­" in t.text:
                    t.text = t.text.replace("­", "")
            first = next((t for t in p._p.iter(qn("w:t")) if t.text), None)
            if first is not None and first.text.startswith(" ") and p.text.strip() in (
                    "Reference Cardiopulmonary Sound Collection and Validation", "Data Organization and Preparation for Analysis"):
                first.text = first.text.lstrip()
        c.log.append((c.section, "Revised", "stray soft hyphen and leading spaces", "removed", WHY))
    # 5 Dec 2026, second round of reviewer fixes (build/style/fixes_2026_12_05b.py).
    import fixes_2026_12_05b
    c.sec("Reviewer fixes, second round")
    _apply_pairs(c, fixes_2026_12_05b.CHAPTERS[n])
    print("  reviewer fixes (2):", c.label, fixes_2026_12_05b.chapters_layout(c, n))
