"""Fixes from the five-reviewer check of the Final Papers folder (5 Dec 2026; user: "fix all of them then commit and
push"). Reviewers: methods and statistics, citations (checked on the web), cross-document consistency, clinical and
ethics, writing and structure. Every finding was checked against the papers and the result files before it was
written here; numbers recomputed in this session are noted beside them.

IMRAD and PLAN are (old, new) pairs for final_fixes.apply, run just before the tables are styled, so each `old` is the
text of the finished paper. CHAPTERS[n] pairs run after the chapters' American-spelling pass, for the same reason.
"""

# ---------------------------------------------------------------- shared sentences
NOISE_PATIENT = ("Because cycles from one patient are not independent, the comparison was repeated per patient with the "
                 "Wilcoxon signed-rank test on each patient's share of cycles classified correctly: more of the 31 "
                 "patients were classified worse than better at every level (20 dB: 17 against 6; 10 dB: 21 against 4; "
                 "5 dB: 21 against 5; Holm-adjusted p = .031, .015 and .015).")
# recomputed 5 Dec from model-rebuild/results/stats/jamovi_test_cycles.csv (scipy wilcoxon, Holm by hand)

DESIGN_AND_DATA = ("This comparison changed the architecture and the training data together. On the 31 test "
                   "patients, the fusion network trained on ICBHI alone scored 36.7 percent and the MFCC network "
                   "trained with SPRSound also 36.7 percent, against 35.0 percent for the MFCC network on ICBHI alone, "
                   "so each change added about two points and the 5.9-point gain is their combined effect.")
# final-test-log.csv: fusion-eval fdc3 0.3667; icbhi+sprs single_mfcc 0.3674; baseline 0.3504

HEART_LIMITS = (" Three further limits apply: heart rate is read from the median interval between first heart sounds "
                "and has not been tested in irregular rhythms such as atrial fibrillation; CirCor's murmurs come mostly "
                "from children with congenital heart disease, unlike the valve disease more common in adults; and "
                "recording with the diaphragm alone under-captures low-pitched sounds such as S3, S4 and the diastolic "
                "rumble of mitral stenosis.")

TREND = (" The score has not been calibrated against reference labels, so a change in it shows a change in the model's "
         "output, not in the lungs.")

PROTOTYPE = (" Resondi is an unregistered research prototype, not approved by the Philippine Food and Drug "
             "Administration for clinical use. A Healthy result cannot rule out a wheeze, since the classifiers missed "
             "most wheezes, and a result without a murmur flag cannot rule out a murmur.")

# ---------------------------------------------------------------- IMRaD (British spelling)
IMRAD = [
    # valve areas (clinical reviewer): the first four in the listed order include Erb's point and omit the mitral area
    ("The first four are the standard valve auscultation points and match",
     "The aortic, pulmonic, tricuspid and mitral areas are the standard valve auscultation points and match"),
    # cross-validation: the fifteenth comparison was 32.94 against 33.13 percent (cv-results.json, seed 11, fold 4)
    ("the fusion network scored higher on 14 of the 15 seed-and-fold comparisons, the fifteenth being a tie.",
     "the fusion network scored higher on 14 of the 15 seed-and-fold comparisons and was 0.2 points lower on the "
     "fifteenth."),
    ("On the 230 SPRSound test children, the fold models averaged 56 percent.",
     "On the 230 SPRSound test children, the fold models averaged 56 percent. " + DESIGN_AND_DATA),
    # the device recordings come from the field build (electret microphone), not the INMP441
    ("whose digital microphone sounds different,", "whose microphone differs from those of the public databases,"),
    # rule layer: design, not running
    ("A rule-based interpretation layer operates above the classifier (Figure 7). Per-zone classifications are mapped "
     "by six explicit rules", "A rule-based interpretation layer is designed to operate above the classifier (Figure 7). "
     "In that design, per-zone classifications would be mapped by six explicit rules"),
    ("Patterns matching none of the defined rules default to", "Patterns matching none of the defined rules would default to"),
    ("The rules operate on four zones:", "The rules are specified for four zones:"),
    # the original classifier, described in the past tense
    ("Signal Processing and Model Architecture", "Signal Processing and Model Architecture of the Original Classifier"),
    ("Each raw WAV recording is resampled to 16 kHz to provide a consistent rate for processing, then passes through",
     "In the original classifier, each raw WAV recording was resampled to 16 kHz to provide a consistent rate for "
     "processing, then passed through"),
    ("Each segment is divided into short frames,", "Each segment was divided into short frames,"),
    ("which form the input to the classifier. The parameters are given below.",
     "which formed the input to the classifier. The parameters are given below; the rebuilt classifier is described "
     "under Research Question 4."),
    ("The classifier is a convolutional neural network taking the MFCC sequence as its single input (Figure 6). "
     "Convolutional layers extract local patterns from the coefficients over time, pooling layers reduce feature "
     "dimensionality, the result is flattened, and a softmax output layer returns class probabilities",
     "The original classifier was a convolutional neural network taking the MFCC sequence as its single input "
     "(Figure 6). Convolutional layers extracted local patterns from the coefficients over time, pooling layers reduced "
     "feature dimensionality, the result was flattened, and a softmax output layer returned class probabilities"),
    ("The model classifies respiratory sound patterns and does not identify diseases.",
     "Like the rebuilt models, it classified respiratory sound patterns and did not identify diseases."),
    ("The classifier is a one-dimensional convolutional network:", "The classifier was a one-dimensional convolutional network:"),
    # consent (the 83-page paper: consent forms and data recording sheets were used; IRB: written consent, 18+)
    ("who reviewed and consented to the procedure;", "who reviewed and approved the procedure, and consent forms were used;"),
    # heart models through the app's audio path: almost, not exactly, the same (heart-app-path-check.md)
    ("the models gave the same results through the device's 16 kHz audio path",
     "the models gave almost the same results through the device's 16 kHz audio path"),
    ("so the extra resampling costs nothing measurable.",
     "and murmur sensitivity was 69.4 percent against 66.7 percent, so the extra resampling changes the results very "
     "little."),
    # abstract: results go to a practitioner when the patient sends them (stays at or under 250 words)
    ("files each recording by site, analyses it with neural networks, and sends results to a practitioner for review.",
     "files each recording by site, analyses it, and lets patients send results to a practitioner for review."),
    # noise hypothesis: cycle-level McNemar overstates certainty; add the patient-level test
    ("were compared with McNemar's exact test with Holm correction.",
     "were compared with McNemar's exact test with Holm correction, and per patient with the Wilcoxon signed-rank test."),
    ("5 dB: 209 against 72; Holm-adjusted p < .001 at every level).",
     "5 dB: 209 against 72; Holm-adjusted p < .001 at every level). " + NOISE_PATIENT),
    ("Research Question 6: Clean Versus Noise-Contaminated Recordings (Hypothesis 1)",
     "Research Question 6: Clean Versus Noise-Contaminated Recordings (Hypothesis)"),
    ("To test Hypothesis 1,", "To test the hypothesis,"),
    # Table 3: chance applies to balanced accuracy; which rows were pre-specified; the chromagram result
    ("Chance is 25 percent. Intervals are patient-level bootstrap intervals. Each row was named in advance, before the "
     "test patients were scored, except the Edge Impulse build, which was checked against the same patients after export.",
     "Chance is 25 percent for balanced accuracy; for plain accuracy, always answering Healthy would score about 53 "
     "percent on ICBHI as a whole. Intervals are patient-level bootstrap intervals. Each round's primary model was "
     "named in advance, before the test patients were scored: the MFCC network (35.0 percent), the late fusion (32.9 "
     "percent) and the fusion network trained with SPRSound (39.4 percent). The other rows are comparisons, and the "
     "Edge Impulse build was checked against the same patients after export. Among the comparisons, the chromagram "
     "branch alone scored 42.1 percent (31.0–48.7) in the ICBHI-only round; as it was not named in advance, it is a "
     "hypothesis for later testing, not a result."),
    ("MFCC network, best of ten versions", "MFCC network, best of the first ten versions"),
    ("Its first three rows have now been run on public data; the fourth cannot be run on any public dataset.",
     "Its first three rows have now been run on public data; the fourth cannot be run on any public dataset. An MFCC "
     "network trained with SPRSound, not in the table, scored 36.7 percent on the test patients, so the difference "
     "between rows A and C combines the effect of the architecture with that of the added data."),
    # like-for-like comparison with the original model's plain accuracy (leakage-demo.md: 78.5 balanced, 68.9 plain)
    ("and 78.5 percent on the breaths it was trained on, within the 71 to 84 percent the original model reported.",
     "and 78.5 percent balanced accuracy (68.9 percent plain accuracy) on the breaths it was trained on, close to the "
     "71 to 84 percent plain accuracy the original model reported."),
    ("The rebuilt classifier is faster than the original: the fusion network",
     "The rebuilt classifier appears faster than the original, although the two were not timed under the same "
     "conditions: the fusion network"),
    # murmur miss: the interval still includes 80 percent
    ("so the 80 percent sensitivity reached on the validation patients did not hold on new ones.",
     "so it fell short of the 80 percent sensitivity it had reached on the validation patients, although with 36 "
     "murmur patients the 95 percent interval (50.0 to 81.8 percent) still includes 80 percent."),
    # recording-quality denominator was not recorded
    ("and 93 percent of recordings were rated good or acceptable. Recordings were made",
     "and 93 percent of recordings were rated good or acceptable (the number of recordings rated was not recorded). "
     "Recordings were made"),
    # the physicians confirmed the researchers' labels
    ("so that classifications could be checked against expert clinical judgement across adult and paediatric "
     "presentations.",
     "to confirm that the reference labels were consistent with recognised respiratory sound characteristics across "
     "adult and paediatric presentations; this confirmed the researchers' labels and was not independent or blinded "
     "labelling."),
    # trend score and four-week chart
    ("not a medical assessment of lung function.", "not a medical assessment of lung function." + TREND),
    ("against the share of that week's lung recordings classified as normal.",
     "against the share of that week's lung recordings classified as normal, a pairing that sets activity beside "
     "results and does not show that the exercises caused any change."),
    ("has not completed clinical validation.", "has not been clinically validated."),
    # literature claims as the sources state them
    ("Conditions of this kind are, in principle, detectable at the point of first contact:",
     "Many conditions of this kind are, in principle, detectable at the point of first contact, although ischaemic "
     "heart disease itself often produces no abnormal sound:"),
    ("reaches only about 2.7 percent of patients worldwide (Lahham & Holland, 2021).",
     "was available to only about 2.7 percent of people with chronic obstructive pulmonary disease worldwide in 2015 "
     "(Lahham & Holland, 2021)."),
    ("it reaches only about 2.7 percent of chronic obstructive pulmonary disease patients worldwide (Lahham & Holland, "
     "2021)", "it was available to only about 2.7 percent of people with chronic obstructive pulmonary disease "
     "worldwide in 2015 (Lahham & Holland, 2021)"),
    ("outperforming medical students, interns and several residents tested on the same recordings.",
     "outperforming the average medical student, intern, resident and fellow tested on the same recordings."),
    ("(3M, 2025)", "(MDmaxx, n.d.)"),
    ("and they organise recordings by timestamp rather than by anatomical site, which limits their usefulness for "
     "longitudinal comparison.",
     "and filing recordings by anatomical site for comparison between visits is not documented by any vendor "
     "reviewed, which limits their usefulness for longitudinal comparison."),
    ("which are reported here within facilitating conditions.",
     "which are reported here within facilitating conditions; Resondi has not been assessed against these standards."),
    ("The two mid-axillary sites, over the right middle lobe and the lingula,",
     "The two mid-axillary sites, over the lateral lung fields (right middle and lower lobes; lingula and left lower "
     "lobe),"),
    # limitations and safety
    ("The murmur detector also missed its pre-specified sensitivity on the test patients.",
     "The murmur detector also missed its pre-specified sensitivity on the test patients." + HEART_LIMITS),
    ("that arrangement is not a precaution but a requirement.",
     "that arrangement is not a precaution but a requirement." + PROTOTYPE),
    # app safety change (user, 5 Dec 2026: "for the app safety, change the app"; checkpoint 6b1322e2)
    ("the patient sees each result labelled as a screening aid,",
     "the patient sees a result, labelled as a screening aid, only after a practitioner has reviewed it,"),
    ('and each heart recording a cardiac activity plan; no exercise', 'and each heart recording without a murmur flag a cardiac activity plan (a flagged murmur gets no automatic plan, and the practitioner decides); the patient sees a plan only after review, and no exercise'),
    # small slips
    ("This was review at school level", "This was a review at school level"),
    ("Two models are trained on expert-annotated public recordings:", "Two models were trained on expert-annotated public recordings:"),
    ("in terms of: signal quality; clarity, and noise level?", "in terms of signal quality, clarity, and noise level?"),
]

# ---------------------------------------------------------------- research plan (American spelling)
PLAN = [
    # the device that was actually tested (chapters and IMRaD agree; the plan never said so)
    ("Research Question 2 asked for the specifications of the smart stethoscope. In design, it is",
     "Research Question 2 asked for the specifications of the smart stethoscope. The field build tested in this study "
     "differed from the design below in two parts: it used an electret microphone on a MAX4466 preamplifier and sent "
     "recordings to the phone over Bluetooth Low Energy, so the field results in Research Questions 1, 5 and 7 come "
     "from that build. In the version 2.0 design, it is"),
    ("Table 7 summarizes the system-level results of the earlier field evaluation.",
     "Table 7 summarizes the system-level results of the earlier field evaluation, made with the field build (electret "
     "microphone, Bluetooth Low Energy), not version 2.0."),
    # cross-validation
    ("and the fusion network scored higher on 14 of the 15 seed-and-fold comparisons, the other being a tie.",
     "and the fusion network scored higher on 14 of the 15 seed-and-fold comparisons and was 0.2 points lower on the "
     "other."),
    ("Fusion therefore helps once the network has more varied data to learn from, and the fusion network was adopted",
     "On the same test patients, the fusion network trained on ICBHI alone scored 36.7 percent and an MFCC network "
     "trained with SPRSound also 36.7 percent, so the gain is the combined effect of the architecture and the added "
     "data, which these runs cannot separate. The fusion network was adopted"),
    ("The order in which the gains appeared is the lesson: architecture alone moved little, data moved more, and the "
     "data that matter most,", "The lesson is that neither change alone moved the result far, and the data that matter "
     "most,"),
    # detection criterion: balanced accuracy decides
    ("In the testing subset, 52.8 percent of cycles are Healthy, so accuracy must exceed that figure, and balanced "
     "accuracy must exceed 25 percent, before a model can be said to detect anything.",
     "Because 52.8 percent of cycles are Healthy, a model that always answered Healthy would reach 52.8 percent plain "
     "accuracy while detecting nothing; plain accuracy is therefore reported beside that baseline, and balanced "
     "accuracy above 25 percent is the criterion for detecting anything."),
    # noise hypothesis, patient level
    ("(20 dB: b = 183, c = 75, odds ratio 2.44, Holm-adjusted p < .001).",
     "(20 dB: b = 183, c = 75, odds ratio 2.44, Holm-adjusted p < .001). " + NOISE_PATIENT),
    ("McNemar Holm-adjusted p < .001 at each level", "McNemar Holm-adjusted p < .001 at each level; per patient, p = .015 to .031"),
    ("To test Hypothesis 1,", "To test the hypothesis,"),
    ("Research Question 6: Clean Versus Noise-Contaminated Recordings (Hypothesis 1)",
     "Research Question 6: Clean Versus Noise-Contaminated Recordings (Hypothesis)"),
    ("6. Clean vs noise-contaminated (Hypothesis 1)", "6. Clean vs noise-contaminated (hypothesis)"),
    ("Hypothesis 1 has so far been tested for lung sounds only.", "The hypothesis has so far been tested for lung sounds only."),
    # the severity analysis: name the model, and say the app's trend score is a different, uncalibrated number
    ("The severity algorithm was calibrated on the 158 validation recordings",
     "The severity algorithm, computed from the outputs of the single-branch MFCC network chosen on 11 November, was "
     "calibrated on the 158 validation recordings"),
    ("before the longitudinal analysis could count it as real.",
     "before the longitudinal analysis could count it as real. The application's trend score is a separate summary "
     "that has not been calibrated at all."),
    # murmur threshold
    ("so the shortfall lies in a threshold set on 189 validation patients that did not carry over;",
     "so the shortfall most likely lies in the threshold set on 189 validation patients, although the 95 percent "
     "interval still includes 80 percent;"),
    # a Healthy output cannot rule a wheeze out
    ("As a screening aid this is the safer direction of error, but it would overload",
     "As a screening aid this is the safer direction of error for healthy breaths, but the model also missed most "
     "wheezes, so a Healthy output cannot rule a wheeze out; the errors would also overload"),
    ("faster than the original: the fusion network took",
     "apparently faster than the original, although the two were not timed under the same conditions: the fusion "
     "network took"),
    # literature
    ("and current evidence does not support autonomous AI interpretation (Park et al., 2025).",
     "and the external validation of AI interpretation remains limited (Park et al., 2025)."),
    ("(3M, 2025)", "(MDmaxx, n.d.)"),
    ("3M. (2025). Littmann CORE digital stethoscope (Model 8480) [Product listing]. "
     "https://mdmaxx.com/products/3m-8480-littmann-core-digital-stethoscope",
     "MDmaxx. (n.d.). 3M Littmann CORE digital stethoscope (Model 8480) [Product listing]. Retrieved December 5, 2026, "
     "from https://mdmaxx.com/products/3m-8480-littmann-core-digital-stethoscope"),
    # Tariq et al.: keep 793 of 920 (ICBHI; user) and add the study's own count (PMC8875944, Table 7)
    ("chronic obstructive pulmonary disease made up 793 of its 920 recordings (86 percent),",
     "chronic obstructive pulmonary disease made up 793 of the 920 ICBHI recordings (86 percent; the study used 919, "
     "785 of them COPD, after dropping the single asthma recording),"),
    # planned outputs that were not done
    ("and a de-identified research dashboard for model evaluation.",
     "and a de-identified research dashboard for model evaluation (not built in this study)."),
    # pediatric use and the next phase
    ("whereas Resondi targets community and pediatric use.",
     "whereas Resondi targets community and pediatric use; collecting pediatric recordings will need parental "
     "permission and the child's assent."),
    ("Handheld PLA unit, 173 × 80 × 70 mm;", "Version 2.0: handheld PLA unit, 173 × 80 × 70 mm;"),
    ("bill of materials ₱2,775, unit cost ₱4,000",
     "bill of materials ₱2,775, unit cost ₱4,000; field build: electret microphone, Bluetooth Low Energy"),
    ("each heart recording a cardiac activity plan, and a practitioner",
     "each heart recording without a murmur flag a cardiac activity plan (a flagged murmur gets no automatic plan), and "
     "the patient sees results and plans only after a practitioner has reviewed the recording; a practitioner"),
    # small slips
    ("who may comment on it, approve, disapprove, or return its recommendations,",
     "who may comment on them, approve, disapprove, or return their recommendations,"),
]

# ---------------------------------------------------------------- chapters (American spelling; after the US pass)
CHAPTERS = {
    1: [
        ("Results are sent to a practitioner for review, and exercise plans",
         "Patients can send results to a practitioner for review and see each result only after that review, and "
         "exercise plans"),
    ],
    2: [
        ("Murmur – Refers to an extra heart sound produced by turbulent blood flow, heard between the normal heart "
         "sounds.", "Murmur – Refers to a prolonged sound produced by turbulent blood flow, heard during systole or "
         "diastole; extra heart sounds such as S3 and S4 are different sounds."),
        ("commonly described as continuous, high-pitched sounds produced by narrowed airways.",
         "commonly described as continuous, musical sounds, usually high-pitched, produced by narrowed airways; "
         "low-pitched ones are often called rhonchi."),
        ("Their research demonstrates the potential", "Their research demonstrated the potential"),
        ("This approach demonstrates", "This approach demonstrated"),
        ("Their approach demonstrates how", "Their approach demonstrated how"),
        ("This demonstrates the value", "This demonstrated the value"),
        ("Challenge 2022 demonstrates", "Challenge 2022 demonstrated"),
        ("continuous and longitudinal respiratory sound monitoring offer potential benefits",
         "continuous and longitudinal respiratory sound monitoring offers potential benefits"),
        ("Model to Diagnoses the Respiratory Diseases", "Model to Diagnoses [sic] the Respiratory Diseases"),
    ],
    3: [
        ("This was review at school level", "This was a review at school level"),
        ("Research Instrument/ Materials", "Research Instrument/Materials"),
    ],
    4: [
        ("At each level, McNemar's exact test found far more cycles turned from correct to incorrect than the reverse "
         "(Holm-adjusted p < .001 at every level).",
         "At each level, McNemar's exact test found far more cycles turned from correct to incorrect than the reverse "
         "(Holm-adjusted p < .001 at every level). " + NOISE_PATIENT),
        ("Through the application's 16 kHz audio path the results were almost unchanged.",
         "Through the application's 16 kHz audio path the results were almost unchanged (murmur sensitivity 69.4 "
         "percent against 66.7). The murmur results cover 175 of the 189 test patients, because the 14 labeled Unknown "
         "were excluded; the heart-rate results cover all 631 of their recordings."),
        ("has not completed clinical validation.", "has not been clinically validated."),
        ("not a medical assessment of lung function.", "not a medical assessment of lung function." + TREND),
        ("Patients see their own recordings and exercise plans.",
         "Patients see their own recordings, and see each result and exercise plan only after a practitioner has "
         "reviewed the recording."),
        ('and each heart recording a cardiac activity plan; no exercise', 'and each heart recording without a murmur flag a cardiac activity plan (a flagged murmur gets no automatic plan, and the practitioner decides); the patient sees a plan only after review, and no exercise'),
        ("against the share of that week's lung recordings classified as normal.",
         "against the share of that week's lung recordings classified as normal, a pairing that sets activity beside "
         "results and does not show that the exercises caused any change. For AI-assisted summaries, each analysis "
         "comes with a plain-language summary of the recording's sound pattern, framed as a possibility rather than a "
         "diagnosis."),
        ("The fusion network ran without error on all 45 lung recordings stored in the application.",
         "Device Recordings. The fusion network ran without error on all 45 lung recordings stored in the application."),
    ],
    5: [
        ("a significant gain over the single-branch design,",
         "a significant gain over the single-branch network trained on adult recordings alone that came with the added "
         "pediatric recordings as well as the fusion design,"),
        ("5.9 points above the single-branch network (p = 0.008),",
         "5.9 points above the single-branch network trained on ICBHI alone (p = 0.008), a gain that combines the fusion "
         "design with the added pediatric recordings,"),
        ("(McNemar's exact test, Holm-adjusted p < .001 at every level);",
         "(McNemar's exact test, Holm-adjusted p < .001 at every level; per patient, Wilcoxon p = .015 to .031);"),
        ("Same-site comparison, a four-week trend, practitioner-approved exercise plans, and session records were built",
         "Same-site comparison, a four-week trend, plain-language AI-assisted summaries, practitioner-approved exercise "
         "plans, and session records were built"),
        ("Use Resondi only under practitioner supervision, as a recording and review aid,",
         "Use Resondi, an unregistered research prototype, only within an ethics-approved study and under practitioner "
         "supervision, as a recording and review aid,"),
        ("on this evidence that review is a requirement, not a precaution.",
         "on this evidence that review is a requirement, not a precaution." + PROTOTYPE),
    ],
}


def add_lead_ins(doc):
    """IMRaD: the headings Recording Clarity and Ambient Noise Conditions ran straight into their figures; give each a
    one-sentence lead-in in the body style (copied from an existing body paragraph)."""
    import copy
    from docx.oxml.ns import qn
    ps = list(doc.element.body.iter(qn("w:p")))
    text = lambda p: "".join(t.text or "" for t in p.iter(qn("w:t")))
    model = next(p for p in ps if text(p).startswith("Placed in the application, the models gave"))
    done = 0
    for head, sentence in (("Recording Clarity", "Figure 9 shows how the three healthcare professionals rated the "
                            "clarity of the Resondi recordings."),
                           ("Ambient Noise Conditions", "Figure 10 shows the ambient noise measured in the three "
                            "settings where recordings were made.")):
        hits = [p for p in ps if text(p).strip() == head]
        assert len(hits) == 1, (head, len(hits))
        new = copy.deepcopy(model)
        runs = new.findall(qn("w:r"))
        for r in runs[1:]:
            new.remove(r)
        ts = runs[0].findall(qn("w:t"))
        ts[0].text = sentence
        for t in ts[1:]:
            runs[0].remove(t)
        hits[0].addnext(new)
        done += 1
    return done


def cost_table_header(doc):
    """IMRaD: the cost table's narrow Quantity column broke the word; use the standard abbreviation."""
    from docx.oxml.ns import qn
    n = 0
    for tbl in doc.element.body.iter(qn("w:tbl")):
        first = tbl.find(qn("w:tr"))
        cells = first.findall(qn("w:tc")) if first is not None else []
        if cells and "".join(x.text or "" for x in cells[0].iter(qn("w:t"))).strip() == "Materials":
            for x in cells[1].iter(qn("w:t")):
                if x.text and x.text.strip() == "Quantity":
                    x.text = "Qty."
                    n += 1
    assert n == 1, n
    return n
