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
         "to confirm, modify, or reject an AI prediction, or request another recording"),
        ("a reviewer may confirm, disagree with, or request a repeat of a recording or classification",
         "a reviewer may confirm, modify, or reject a classification, or request a repeat recording"),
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
US = [("analysed", "analyzed"), ("favourably", "favorably"), ("judgement", "judgment"), ("programme", "program"),
      ("labelled", "labeled"), ("levelled", "leveled")]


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
    c.global_sub(US, "American spelling, as in the rest of the chapters.")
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
