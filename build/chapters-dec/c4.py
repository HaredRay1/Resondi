"""Chapter 4 (Drive file RESONDI - C4.docx, edited 3 Dec 2026).

The file held the results of another study (body shaming among senior high school students, with ten students'
BMI values and quotes). Everything after the chapter's opening paragraph is replaced by Resondi's results, written
from the final IMRaD (Ahnyccas papers/Resondi-IMRaD-Heart-and-Lung-FINAL). Every number below is from the IMRaD or
model-rebuild/results/accuracy-summary-lung-heart.md. Figures are the IMRaD's own image files.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
FIGS = os.path.join(ROOT, "figures")
sys.path.insert(0, os.path.join(ROOT, "build", "fig"))
import bom_v2  # noqa: E402

FIRST_FIGURE = 5   # Chapter 1 has Figure 1, Chapter 2 Figure 2, Chapter 3 Figures 3 and 4


def apply(c):
    c.sec("Opening")
    c.rep("This chapter mainly presents",
          "This chapter presents the analysis and interpretation of the data gathered in the study. The data are presented and "
          "arranged according to the research questions in the Statement of the Problem in Chapter 1.",
          "Typo (“The date is presented”); points to the eleven research questions.")
    intro = c.find("This chapter presents the analysis")

    m_head = c.find("Problem 1.")
    m_body = c.find("Participant 1, codename")
    m_lead = c.find("Name-Calling.")
    m_cap = c.find("Table 1. Participants")
    m_tbl = c.d.tables[0]

    c.sec("Results")
    c.delete_after(intro, "The rest of the chapter was the results of another study: a body-shaming study of ten senior high "
                          "school students, with their BMI values, coping habits, and interview quotes, and “Problem 1” and "
                          "“Problem 2” repeating the same table. It is not about Resondi and it holds other students' personal data.")

    state = {"a": intro._p, "fig": FIRST_FIGURE, "tbl": 1}
    WHY = "Result from the final IMRaD."

    def put(p):
        state["a"] = p._p if hasattr(p, "_p") else p
        return p

    def blank():
        put(c.new_para(state["a"], m_body, [("", False)], None, log=False))

    def H(text):
        blank()
        put(c.new_para(state["a"], m_head, [(text, True)], WHY))

    def P(text):
        put(c.new_para(state["a"], m_body, [(text, False)], WHY))

    def L(lead, text):
        put(c.new_para(state["a"], m_lead, [(lead + " ", True), (text, False)], WHY))

    def TBL(title, rows, size=10, widths=None):
        n = state["tbl"]
        state["tbl"] += 1
        put(c.new_para(state["a"], m_cap, [(f"Table {n}. ", True), (title, False)], WHY))
        put(c.table(state["a"], m_tbl, rows, WHY, size=size, widths=widths))
        put(c.new_para(state["a"], m_body, [("", False)], None, log=False))
        return n

    def FIG(fname, width, title):
        n = state["fig"]
        state["fig"] += 1
        put(c.picture(state["a"], m_cap, os.path.join(FIGS, fname), width, WHY))
        put(c.new_para(state["a"], m_cap, [(f"Figure {n}. ", True), (title, False)], WHY))
        blank()
        return n

    def nf():
        return state["fig"]

    def nt():
        return state["tbl"]

    # ---------------- Problem 1 ----------------
    H("Problem 1. What is the quality of cardiopulmonary sound recordings captured using Resondi in terms of signal quality, "
      "clarity, and noise level?")
    L("Signal Quality.", "Mean signal strength measured approximately 45 dB for Resondi against approximately 32 dB for a "
      "conventional acoustic stethoscope recorded under the same conditions. Because the decibel scale is logarithmic, the 13 dB "
      "difference corresponds to roughly 4.5 times the sound-pressure amplitude; it is not a ratio of the decibel values. The study "
      "records did not keep the reference level, the make and model of the conventional stethoscope, or how its output was "
      "captured, so the two figures are indicative margins rather than a signal-to-noise ratio. Signal strength alone does not "
      "establish better clinical performance.")
    L("Clarity.", f"Three qualified healthcare professionals rated 68 percent of the recordings good, 25 percent acceptable, and 7 "
      f"percent poor, so 93 percent were usable (Figure {nf()}). The number of recordings rated was not recorded, so only "
      "proportions are reported.")
    FIG("r1_clarity.png", 4.3, "Distribution of Recording Clarity Ratings")
    L("Noise Level.", f"Recordings were made in three settings, with ambient noise of 24 dB in a quiet room, 35 dB in a hospital "
      f"ward, and 42 dB in a community area (Figure {nf()}). The device recorded in all three, a range that covers the conditions "
      "expected in primary care.")
    FIG("r2_noise.png", 4.3, "Ambient Noise Levels Across Three Recording Environments")

    # ---------------- Problem 2 ----------------
    H("Problem 2. What are the specifications of the Resondi Smart Stethoscope in terms of design, components, and cost?")
    L("Design.", "The field build that was evaluated joined a conventional acoustic chest piece and silicone tubing to an electret "
      "microphone on a MAX4466 preamplifier, an ESP32 microcontroller, Bluetooth Low Energy communication, MicroSD storage, a 20 × 4 "
      "character LCD for device status, and a 10,000 mAh power bank, in a 3D-printed polylactic acid (PLA) casing. All results in "
      f"this chapter were obtained with that build. The device has since been revised as version 2.0 (Figure {nf()}), a handheld "
      "unit of 173 × 80 × 70 mm with two buttons, in which an INMP441 digital MEMS microphone is read over I²S with no analogue "
      "preamplifier and Bluetooth is replaced by a Wi-Fi access point through which a phone's browser connects to the device "
      "directly. The figure is a concept render from the team's 3D model, which measures about 160 × 100 × 60 mm. Version 2.0 was not "
      "used in this evaluation, and whether it changes recording quality has not yet been measured.")
    FIG("Resondi-Device-3D-Labelled.png", 4.7, "The Resondi Smart Stethoscope, Version 2.0, with Components Identified")
    L("Components.", "Both builds record 16 kHz, 16-bit mono WAV files and save each recording with its anatomical site and time. "
      "The application guides recording at seven lung sites, the trachea followed by six lung fields in left-right pairs, and, in "
      "Heart Mode, at five cardiac sites: the aortic, pulmonic, tricuspid, and mitral areas and Erb's point.")
    t = nt()
    L("Cost.", f"Table {t} and Figure {nf()} present the cost of materials of one version 2.0 unit, a total of ₱2,775.00. The parts "
      "that capture the sound, the stethoscope set and the microphone, take the largest share at 29.2 percent, followed by the "
      "power supply at 18.0 percent and the display and controls at 14.1 percent. Prices are preliminary Philippine-market "
      "estimates and vary with supplier and shipping. The total leaves out a battery protection circuit and a charging module, "
      "which the final design needs; the fully loaded unit cost of ₱4,000 adds ₱625 for these and a production allowance and ₱600 "
      "for assembly and calibration.")
    TBL("Cost of Materials of One Version 2.0 Device", bom_v2.table_rows(), size=10, widths=[3.0, 0.9, 1.0, 1.0])
    FIG("Resondi-Cost-Breakdown.png", 3.0, "Cost Breakdown of the Version 2.0 Device")

    # ---------------- Problem 3 ----------------
    H("Problem 3. What are the specifications of the Resondi Cardiopulmonary Monitoring Platform in terms of user interface, "
      "system architecture, role-based access, and data management?")
    f1 = nf()
    L("User Interface.", "The platform is a web application in English and Filipino with separate Lung and Heart modes, each "
      "guiding the user through its sites on a body diagram and filing every recording by site, with a recording history, a "
      f"same-site comparison, and trend charts (Figure {f1}). The welcome screen states, before sign-in, that the analysis is a "
      "screening aid produced by a model that has not completed clinical validation.")
    L("System Architecture.", "The system has three tiers: the device, which records to its MicroSD card; the transfer, in which a "
      "phone joins the device's Wi-Fi network, downloads the recordings from the device page, and uploads them through the "
      "application's transfer page, since an automatic gateway is not yet built; and the platform, which stores each recording "
      "against the patient's record, runs the lung and heart sound models in the browser, and presents every result for "
      f"practitioner review (Figure {f1 + 1}).")
    L("Role-Based Access.", "Patients see their own recordings and exercise plans. A verified practitioner sees only the recordings "
      "sent for review and the patients assigned to them, and approves, disapproves, or requests further review of each recommended "
      "exercise before the patient can start it. The administrator manages accounts, verifies practitioners' credentials, and "
      f"reviews an activity log, and is stated on screen not to act as a medical practitioner (Figure {f1 + 2}).")
    L("Data Management.", "Each recording is stored with its anatomical site, date, analysis, and review status. The history lists "
      "every recording by site and shows whether it has been sent to a practitioner, and the trend view plots a recording score "
      "from 0 to 100 over time, which the screen describes as a tracking summary of the model's classification, not a medical "
      "assessment of lung function. Model scores are labelled as scores, not as accuracy.")
    FIG("ui1_patient.png", 6.0, "Patient Screens of the Resondi Application")
    FIG("ui2_records.png", 6.0, "Recording Transfer, History, Result, and Trend Screens")
    FIG("ui3_practitioner.png", 6.0, "Practitioner and Administrator Screens")

    # ---------------- Problem 4 ----------------
    H("Problem 4. What are the specifications of the Resondi cardiopulmonary sound analysis system in terms of audio "
      "preprocessing method, feature representations, CNN branch architecture, and feature-fusion architecture?")
    L("Audio Preprocessing and Feature Representations.", "The analysis system resamples audio to 16 kHz mono and cuts it into "
      "1-second windows, each band-limited to 100 to 3,900 Hz and levelled before its features are computed. Its feature "
      "representations are mel-frequency cepstral coefficients (MFCCs), a log-power spectrogram, and a chromagram.")
    L("CNN Branch and Feature-Fusion Architecture.", "Each representation feeds its own CNN branch, and the fusion layer joins the "
      f"three branch outputs into a dense layer with a softmax over the four sound classes (Figure {nf()}). Heart sounds are "
      "analysed by two separate models: a segmentation model that times the first and second heart sounds (S1 and S2) and gives the "
      "heart rate, and a murmur detector.")
    FIG("p2_fusion.png", 6.0, "The Three-Branch Feature-Fusion Classifier as Built")
    L("Performance of the Original Model.", "Of fifteen field recordings compared against reference labels, six matched, an "
      f"agreement of 40 percent with a 95 percent Wilson score interval of 19.8 to 64.3 percent (Figure {nf()}). An exact binomial "
      "test against the 25 percent expected by chance returned p = 0.148. The interval contains both chance and a usefully "
      "performing classifier, so fifteen recordings cannot support a conclusion about accuracy, and none is drawn. The original "
      "model was also trained on data that were not divided by patient, so its scores on its own database are inflated and are not "
      "reported.")
    FIG("r4_agreement.png", 4.6, "Classification Agreement Against Reference Labels, with the 95% Wilson Interval")
    t = nt()
    L("Performance of the Rebuilt Lung Model.", "Divided by patient, the rebuilt three-branch fusion network trained on ICBHI 2017 "
      "and SPRSound reached 40.0 percent balanced accuracy (95 percent CI 35.9 to 43.5) in five-fold cross-validation across all "
      "126 ICBHI patients, against 34.0 percent for the single-branch MFCC network and 25 percent expected by chance (Table "
      f"{t}). The paired difference of 5.9 percentage points (95 percent CI 1.0 to 10.3) was significant (one-sided p = 0.008), and "
      f"the fusion network scored higher in every fold (Figure {nf()}). On the 230 SPRSound test children it reached 56.3 percent. "
      "Recall was 56 percent for crackles, 40 percent for healthy, 38 percent for wheezing, and 26 percent for wheezing with "
      "crackles. None of these figures comes from Resondi device recordings.")
    TBL("Balanced Accuracy of the Rebuilt Lung Models on Patients Not Used in Training", [
        ["Model and test", "Patients", "Balanced accuracy (95% CI)", "Accuracy", "Macro F1"],
        ["Fusion network, 5-fold cross-validation", "126 adults (ICBHI)", "40.0% (35.9–43.5)", "43.0%", "0.37"],
        ["Same, held-out children", "230 children (SPRSound)", "56.3%", "–", "–"],
        ["Fusion network, pre-specified test", "31 adults (ICBHI)", "39.4% (28.4–44.6)", "47.2%", "0.38"],
        ["Same, held-out children", "230 children (SPRSound)", "57.2% (46.7–63.4)", "66.2%", "0.45"],
        ["MFCC network, 5-fold cross-validation", "126 adults (ICBHI)", "34.0% (30.4–38.2)", "36.6%", "0.31"],
    ], size=10)
    FIG("j1_cv_folds.png", 3.2, "Balanced Accuracy of the Two Architectures in Each of the Five Folds")
    t = nt()
    L("Performance of the Heart-Sound Models.", "On 189 CirCor test patients, none of whom contributed to training, the timing "
      "model found 96.8 percent of S1 and 97.3 percent of S2 sounds within 100 ms, and its heart rate had a mean absolute error of "
      f"3.0 beats per minute (95 percent CI 2.5 to 3.6), within 5 beats per minute on 85 percent of recordings (Table {t}; Figure "
      f"{nf()}). The murmur detector found 24 of the 36 test patients with a murmur, a sensitivity of 66.7 percent (95 percent CI "
      "50.0 to 81.8), short of its pre-specified 80 percent target, with a specificity of 97.1 percent and an AUROC of 0.96. "
      "Through the application's 16 kHz audio path the results were almost unchanged. The models have not been tested on Resondi "
      "heart recordings.")
    TBL("Results of the Heart-Sound Models on 189 CirCor Test Patients", [
        ["Model", "Measure", "Result (95% CI)"],
        ["Heart-sound timing", "S1 found within 100 ms", "96.8%"],
        ["", "S2 found within 100 ms", "97.3%"],
        ["", "Heart rate, mean absolute error", "3.0 BPM (2.5–3.6)"],
        ["", "Recordings within 5 BPM", "85%"],
        ["Murmur detection", "Sensitivity", "66.7% (50.0–81.8)"],
        ["", "Specificity", "97.1% (93.9–99.3)"],
        ["", "AUROC", "0.96 (0.92–0.99)"],
        ["", "Cohen's kappa", "0.70 (0.54–0.82)"],
    ], size=10)
    FIG("r6_heart_rate.png", 3.2, "Estimated Against Reference Heart Rate on 631 CirCor Test Recordings")
    P("The fusion network ran without error on all 45 lung recordings stored in the application. On the 26 unique recordings "
      "made with the Resondi device, it chose Healthy for 16, Wheezing with Crackles for 6, Wheezing for 3, and Crackles for 1, with "
      f"a median top-class score of 41 percent (Figure {nf()}), where the model it replaced had given only 27 to 34 percent. It "
      "therefore separates the classes more clearly on device audio, but whether its choices are correct cannot be read from these "
      "recordings, because none of them has a reference label.")
    FIG("r5_device.png", 6.0, "Top-Class Score of the Deployed Fusion Network on 26 Resondi Device Recordings")

    # ---------------- Problem 5 ----------------
    H("Problem 5. What is the response time of the Resondi system in terms of smart-stethoscope connection, sound recording, "
      "recording-quality assessment, signal preprocessing, and classification output?")
    t = nt()
    P(f"Table {t} and Figure {nf()} give the mean time of each stage in the field system. The recording-quality check is the stage "
      "that limits use: it takes longer than the 15-second recording it assesses, so across the seven lung sites the check alone "
      "would add about 17 minutes to an examination, and more with Heart Mode. The rebuilt fusion network took a median of 2.0 "
      "seconds per recording in the application, including fetching the audio, and the heart-sound models took under 1 second "
      "once loaded.")
    TBL("Mean Duration of Each Processing Stage in the Field System", [
        ["Stage", "Mean time (seconds)"],
        ["Device connection", "4.55"],
        ["Sound recording", "15.00"],
        ["Recording-quality assessment", "144.68"],
        ["Signal preprocessing", "20.91"],
        ["Classification output", "3.97"],
    ], size=11)
    FIG("r3_response.png", 5.9, "Mean Duration of Each Processing Stage")

    # ---------------- Problem 6 ----------------
    H("Problem 6. Is there a significant difference in the classification performance of the CNN-fusion model between clean and "
      "noise-contaminated cardiopulmonary sound recordings?")
    t = nt()
    P("To test Hypothesis 1, Gaussian noise was added to every test window at signal-to-noise ratios of 20, 10, and 5 dB, and the "
      "same 1,051 cycles of the 31 ICBHI test patients were classified again by the single-branch MFCC network chosen on 11 November "
      "2026, before the fusion network was adopted. Balanced accuracy fell from 35.0 percent on clean audio to 26.6, 25.4, and 25.3 "
      f"percent, that is, to chance (Table {t}). At each level, McNemar's exact test found far more cycles turned from correct to "
      "incorrect than the reverse (Holm-adjusted p < .001 at every level). The null hypothesis was therefore rejected: "
      "classification performance differs significantly between clean and noise-contaminated recordings, and noise even milder than "
      "the ward and community conditions measured in the field reduces the classifier to chance. The fusion network now in the "
      "application has not yet been tested under added noise.")
    TBL("Classification of the Same Test Cycles Before and After Added Noise", [
        ["Condition", "Balanced accuracy", "Correct → incorrect", "Incorrect → correct", "Holm-adjusted p"],
        ["Clean", "35.0%", "–", "–", "–"],
        ["20 dB", "26.6%", "183", "75", "< .001"],
        ["10 dB", "25.4%", "205", "69", "< .001"],
        ["5 dB", "25.3%", "209", "72", "< .001"],
    ], size=10)

    # ---------------- Problem 7 ----------------
    H("Problem 7. Is there a significant difference between the classification performance obtained from reference-dataset "
      "recordings and that obtained from Resondi device recordings?")
    P("Hypothesis 2 could not be tested: no Resondi device recordings with independent, clinician-assigned labels exist yet, and "
      "the 15 field-test recordings are not linked to their reference labels in the study records. Descriptively, when the model "
      "deployed at the time was run on the 33 stored Resondi device recordings, its highest class score was only 27 to 34 percent "
      "(median 30 percent), close to the 25 percent of a uniform guess, compared with 41 to 48 percent on reference-style "
      "recordings. Normalizing the loudness of every device recording changed none of the 33 labels, which points to the "
      "microphone rather than the recording level. The null hypothesis can be neither rejected nor retained on the present data.")

    # ---------------- Problem 8 ----------------
    H("Problem 8. Is there a significant difference between the recording quality of a conventional stethoscope and Resondi?")
    P("Hypothesis 3 was not tested inferentially, because the paired raw measurements behind the 45 dB and 32 dB figures were not "
      "retained. Descriptively, Resondi recorded a signal about 13 dB stronger than the conventional stethoscope, about 4.5 times "
      "the amplitude, and 93 percent of its recordings were rated good or acceptable. These are indicative margins rather than a "
      "test of difference, so the null hypothesis can be neither rejected nor retained on the present data.")

    # ---------------- Problem 9 ----------------
    H("Problem 9. What is the level of acceptance of end users toward Resondi in terms of user-friendliness, usability, "
      "durability, functionality, and perceived usefulness for community-based monitoring?")
    t = nt()
    P("Twenty-seven respondents completed the acceptance questionnaire on the earlier version of the system, which ran the original "
      "classification model: 13 patients, 13 general respondents, and one health practitioner. Across the twelve five-point Likert "
      f"items, overall acceptance was 3.95, interpreted as Agree (Table {t}). Effort expectancy reached acceptable reliability "
      "(α = 0.76); facilitating conditions (α = 0.59) and performance expectancy (α = 0.51) fell below the conventional 0.70, so "
      "the constructs are presented descriptively rather than as validated scales. Social influence is a single item, for which no "
      "alpha is computed.")
    TBL("End-User Acceptance by UTAUT Construct (n = 27)", [
        ["Construct", "Weighted mean", "SD", "Cronbach's α", "Interpretation"],
        ["Performance expectancy", "4.09", "0.59", "0.51", "Agree"],
        ["Effort expectancy", "4.09", "0.60", "0.76", "Agree"],
        ["Facilitating conditions", "3.84", "0.61", "0.59", "Agree"],
        ["Social influence", "3.63", "1.21", "–", "Agree"],
        ["Overall", "3.95", "", "", "Agree"],
    ], size=10)
    P("Twenty-one of 27 respondents (78 percent) indicated that peers or colleagues encourage use of the device, and 20 of 27 (74 "
      "percent) reported that their institution provides resources to use it. Access to training and technical support was the "
      "least certain response: 12 respondents (44 percent) answered maybe, 8 (30 percent) yes, and 7 (26 percent) no. Eleven "
      "respondents (41 percent) reported prior experience with medical devices or health applications. The study's full report "
      "states that the three patients recorded at the private hospital also took part in the survey; the records do not show "
      "whether all three are among the 27 responses analysed.")
    P("Two physicians also rated the prototype on the study's instrument validation form. On 29 August 2026 the first rated "
      "general relevance, functionality, performance and usability, and accessibility 4 of 5 and reliability 3 of 5, and, as a "
      "practitioner, clinical relevance, clinical appropriateness, and information clarity 4 of 5 and patient safety and clinical "
      "usefulness 3 of 5. On 31 August 2026 the second rated accessibility 4 of 5, general relevance and performance and usability "
      "3 of 5, and functionality and reliability 2 of 5, and, as a practitioner, information clarity 4 of 5, clinical relevance and "
      "clinical appropriateness 3 of 5, and patient safety and clinical usefulness 2 of 5. On a separate expert form, the first "
      "physician judged the conventional stethoscope better for the clarity of lung sounds, ease of use, and overall practicality, "
      "and Resondi better for identifying auscultation areas and for keeping sounds accessible for monitoring, recommended better "
      "audio capture, and judged that Resondi can serve as a supplementary tool for lung auscultation.")
    P("Mapped to the five aspects named in the question, effort expectancy is the closest measure of user-friendliness and "
      "usability (4.09) and performance expectancy of perceived usefulness for community-based monitoring (4.09). Functionality "
      "was rated only by the two physicians (4 and 2 of 5), and durability was not measured, so the answer to this question is "
      "partial. These ratings are of the earlier version; the current version, with the rebuilt classifier and the heart-sound "
      "models, has not yet been surveyed.")

    # ---------------- Problem 10 ----------------
    H("Problem 10. What are the preferences of end users regarding instructional support for Resondi in terms of diagram-based "
      "auscultation-zone guidance, device manual clarity, overall ease of learning and self-use, and app navigation flow?")
    P("This question is not yet answered. The questionnaire contained no items on diagram-based zone guidance, manual clarity, ease "
      "of learning, or app navigation, and its open-ended items returned no responses. The nearest evidence is that access to "
      "training and technical support was the least certain item: 12 of 27 respondents (44 percent) answered maybe, 8 (30 percent) "
      "yes, and 7 (26 percent) no. A short survey on the four named aspects, given after a guided examination, is needed to answer it.")

    # ---------------- Problem 11 ----------------
    H("Problem 11. How can Resondi support longitudinal cardiopulmonary monitoring and practitioner-supervised rehabilitation "
      "through repeated sound recordings, comparison of monitoring records, AI-assisted summaries, and practitioner-approved "
      "recommendations?")
    P("The functions were built and run in the application, but none was evaluated with users. For longitudinal comparison, a "
      "recording's page shows the two most recent recordings from the same anatomical site side by side, with each one's "
      "classification and the number of days between them, and a four-week chart sets the number of exercises a patient completed "
      "each week against the share of that week's lung recordings classified as normal. For rehabilitation support, each lung "
      "result generates a suggested breathing-exercise plan matched to its sound class, and each heart recording a cardiac activity "
      "plan; no exercise can be started until a practitioner with the matching specialization has approved it, a guided session "
      "player then leads the patient through it, and each completed session is recorded.")
    P("None of these functions has been measured. No patient was recorded repeatedly over time, so no change between visits has "
      "been observed; no rehabilitation outcome was recorded; and the number of results reviewed and the time a review takes were "
      "not measured. They are reported as built, not as shown to work.")

    # ---------------- Limitations ----------------
    H("Limitations")
    P("Seven limitations bear directly on the interpretation of these findings.")
    for lead, text in [
        ("Sample size.", "Fifteen paired recordings are insufficient to establish classification performance; the wide confidence "
         "interval reported above is the direct consequence."),
        ("Accuracy on the device is unmeasured.", "Every accuracy figure for the rebuilt classifier comes from public databases "
         "recorded on other stethoscopes. The fusion network has been run on 26 recordings from the Resondi device, but none has a "
         "reference label, and a change of recording device alone can reduce a model to chance."),
        ("Training data.", "ICBHI 2017 was collected from adults in Portugal and Greece, and SPRSound from children in China. Neither "
         "contains Filipino patients, and transfer to Philippine patients has not been established."),
        ("Original evaluation partition.", "The original model's database was not divided by patient: overlapping segments of the "
         "same patient's audio fell on both sides of every split, so its scores are inflated and are not reported as evidence of "
         "performance."),
        ("Repeated use of the test patients.", "The 31 ICBHI test patients were scored three times, once per round, each time with "
         "the primary model fixed in advance; the cross-validation across all 126 patients guards against a lucky split."),
        ("The heart models are untested on the device.", "Their results come from CirCor, children recorded in Brazil on another "
         "stethoscope; the device's response at the lowest heart-sound frequencies has not been measured; the cardiologist's check "
         "of the dataset's labels had not been returned when the models were trained; and the murmur detector missed its "
         "pre-specified sensitivity."),
        ("Speed of automated quality control.", "At a mean of 145 seconds per recording, the quality check is too slow to run "
         "routinely before classification, so quality control still rests largely with the reviewing practitioner."),
    ]:
        L(lead, text)
