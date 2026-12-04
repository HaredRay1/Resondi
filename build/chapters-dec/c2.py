"""Chapter 2 (Drive file AUSCULTA Chapt-2.docx, edited 13 Nov 2026).

Find prefixes use the text as it is in the file, so they still say "Ausculta"; the rename happens at save.
"""
import re

STEPS = {"I": "I. Introduction", "II": "II. Cite the Concept or Theory", "III": "III. Critique the Concepts",
         "IV": "IV. Contrast the Concepts", "V": "V. Come Up With Your Stand",
         "VI": "VI. Cite Further in Support of Your Stand", "VII": "VII. Connect the Concepts to Your Research Work",
         "VIII": "VIII. Conclusion"}
STEP_RE = re.compile(r"^\s*(VIII|VII|VI|IV|V|III|II|I)\s*[.–\-]\s*\S")

TERMS = [  # (insert after the definition starting with, new definition)
    ("Auscultation –", "Balanced Accuracy – Refers to the average of the recall of each class, which is not inflated when one class is more common than the others. In this study, it is the main measure of the lung model's performance, with 25 percent expected by chance across four classes."),
    ("Cardiopulmonary Monitoring –", "Chromagram – Refers to an audio representation that shows how the energy of a sound is distributed across the twelve pitch classes over time. In this study, it is one of the three representations used by the lung fusion model."),
    ("Chromagram –", "CirCor DigiScope Dataset – Refers to a public collection of heart sound recordings from children and adolescents in Brazil, with murmur and heart-sound annotations (Oliveira et al., 2022). In this study, it was used to train and test the heart-sound models."),
    ("Data Classification –", "Data Leakage – Refers to information from the test data reaching a model during training, which makes its reported performance higher than it would be on new data. In this study, it describes the original model's random division of recordings, which is why the rebuilt models were divided by patient."),
    ("ESP32 –", "Feature Fusion – Refers to combining several representations of the same input in one model. In this study, the lung model processes MFCCs, a spectrogram, and a chromagram in three CNN branches and joins them before classification."),
    ("Feature Fusion –", "Heart Mode – Refers to the part of Resondi that guides recording at five cardiac sites: the aortic, pulmonic, tricuspid, and mitral areas and Erb's point. In this study, heart recordings were stored by site for practitioner review and could be analyzed by the heart-sound models."),
    ("Heart Mode –", "ICBHI 2017 Respiratory Sound Database – Refers to a public database of 920 lung sound recordings from 126 patients, with crackles and wheezes annotated for each breathing cycle (Rocha et al., 2019). In this study, it is the main reference dataset for the lung model."),
    ("Machine Learning –", "Mel-Frequency Cepstral Coefficients (MFCCs) – Refers to a compact description of the spectrum of a sound on a frequency scale close to human hearing. In this study, they are one of the three representations used by the lung fusion model."),
    ("Monitoring System –", "Murmur – Refers to an extra heart sound produced by turbulent blood flow, heard between the normal heart sounds. In this study, the heart-sound model flags whether a murmur is present; it does not identify its cause."),
    ("Normal Respiratory Sounds –", "Patient-Wise Division – Refers to dividing data so that all recordings of one patient fall in the same set. In this study, it was used for the rebuilt lung and heart models so that every test patient was unseen in training."),
    ("Patient-Wise Division –", "Practitioner Review – Refers to the step in which a qualified health professional examines a recording and its analysis. In this study, every result is sent to a practitioner, who confirms or rejects it and approves exercise plans before a patient can start them."),
    ("Spectrogram –", "SPRSound – Refers to the SJTU Paediatric Respiratory Sound Database, a public collection of lung sounds from children in China (Zhang et al., 2022). In this study, it was added to the lung model's training data."),
    ("SPRSound –", "Unified Theory of Acceptance and Use of Technology (UTAUT) – Refers to a theory that explains the intention to use a technology through performance expectancy, effort expectancy, social influence, and facilitating conditions (Venkatesh et al., 2003). In this study, it is the basis of the acceptance questionnaire."),
]

FRAMEWORK = [
    [("This study rests on three bodies of theory, one for each thing it set out to measure: how a recording becomes a "
      "classification, whether a recording can be trusted and compared over time, and whether people will accept the system.", False)],
    [("Digital signal processing and supervised machine learning with feature fusion. ", True),
     ("A sound can be treated as a signal and transformed into features that describe its frequency content over time. In "
      "supervised learning, a model learns the relationship between such features and labels from annotated examples, and is then "
      "tested on data it did not learn from (Pramono et al., 2017; Rocha et al., 2019). Feature fusion extends this by giving the "
      "model several representations of the same sound at once: Tariq et al. (2022) combined mel-frequency cepstral coefficients "
      "(MFCCs), a spectrogram, and a chromagram, each processed by its own convolutional branch, for lung and heart sound "
      "classification. Resondi's lung model follows that design. The theory also sets the condition for a fair test: an estimate "
      "is meaningful only if the test patients are independent of the training patients. This is why the rebuilt models were divided "
      "by patient and why the original model's scores, which were not, are not reported as evidence of performance.", False)],
    [("Measurement reliability and longitudinal observation. ", True),
     ("A comparison between two recordings is informative only if a difference between them reflects the patient and not the "
      "procedure. This is why the study fixes the recording sites and their order, seven lung sites and five cardiac sites, and "
      "assesses recording quality separately from classification (Tzeng et al., 2025). Longitudinal observation extends the same "
      "logic over time by pairing recordings of the same site across visits. In this study it shapes the design of the platform, but "
      "it was not itself evaluated, because no participant was recorded repeatedly.", False)],
    [("Unified Theory of Acceptance and Use of Technology (UTAUT). ", True),
     ("Venkatesh et al. (2003) propose that the intention to use a technology depends on performance expectancy, effort "
      "expectancy, social influence, and facilitating conditions. These four constructs organize the acceptance questionnaire and "
      "the end-user results. Acceptance measured this way describes readiness to use the prototype; it does not establish clinical "
      "effectiveness.", False)],
]

IPO = {
    "Figure 4 represents": "Figure 2 represents the conceptual model of this study. The model was designed using the research questions "
        "and the objectives of the study. It has three parts, the input, the process, and the output, and each corresponds to the "
        "statements of the problem and to the theories adopted in the theoretical framework.",
    "For the input part": "For the input part, it includes the variables of the study. These are the specifications of the Resondi "
        "device and platform, covering the hardware components, cost of materials, user interface, role-based access, and data "
        "management; the lung sound recordings, drawn from the ICBHI 2017 Respiratory Sound Database (126 patients, 6,898 breathing "
        "cycles), SPRSound (children), and recordings made on the Resondi device at seven standardized sites (six lung fields and the "
        "trachea); the heart sound recordings, drawn from the CirCor DigiScope Phonocardiogram Dataset and from device recordings at "
        "the four valve areas and Erb's point; the recording-quality indicators of signal strength, clarity ratings, and ambient noise "
        "in three settings; the response times of device connection, sound recording, recording-quality assessment, signal "
        "preprocessing, and classification output; and the acceptance ratings of 27 end-user respondents.",
    "For the process part": "For the process part, it contains the developmental and analytical methods applied to those variables. "
        "These are the design and development of the smart stethoscope (ESP32 microcontroller, acoustic chest piece, electret "
        "microphone with MAX4466 preamplifier, Bluetooth Low Energy, MicroSD storage, and a 20 × 4 LCD) and of the web-based "
        "monitoring platform with separate Lung and Heart modes; audio preprocessing by resampling to 16 kHz, band-limiting, "
        "normalization, and segmentation into 1-second windows; feature extraction of MFCCs, a spectrogram, and a chromagram; the "
        "training of the three-branch CNN fusion model for the four lung-sound classes and of the heart-sound timing and murmur "
        "models; and the statistical treatment using mean, standard deviation, weighted mean, and Cronbach's alpha, a 95 percent "
        "Wilson score interval and an exact binomial test against 25 percent chance, balanced accuracy with patient-level bootstrap "
        "confidence intervals, and McNemar's exact test for clean versus noise-contaminated recordings, at the 0.05 level of significance.",
    "For the output part": "For the output part, it contains the outcomes of the processed variables. These are a developed and "
        "documented Resondi smart stethoscope and monitoring platform with guided auscultation at seven lung sites and five cardiac "
        "sites; the determined recording quality and measured response times; the classification performance of the lung and heart "
        "sound models; the result of the hypothesis test on noise; and the assessed level of end-user acceptance.",
}


def apply(c):
    ps = c.paras()
    m_theme = c.find("Theme 3 CNN-BASED")          # theme heading format
    m_intro = c.find("I. Introduction")            # bold "I. Introduction" of Theme 3
    m_step = c.find("II. Cite the Concept or Theory")  # Heading 2 step format

    c.sec("Theme headings")
    from docx.oxml.ns import qn
    for p in c.paras():
        if p.text.strip().startswith(("Theme ", "AI-Assisted Cardiopulmonary Sound Classification")):
            ppr = p._p.find(qn("w:pPr"))
            num = ppr.find(qn("w:numPr")) if ppr is not None else None
            if num is not None:
                ppr.remove(num)
                c.log.append((c.section, "Revised", p.text.strip()[:60], "(list letter removed)",
                              "The theme headings carried list letters (A., B., …) that did not match their theme numbers."))

    c.sec("Opening")
    c.rep("This chapter presents the relevant literature",
          "This chapter presents the relevant literature and studies, local and foreign, taken from books, journals, published "
          "theses and dissertations, and the internet.", "Grammar.")

    c.sec("Theme headings")
    c.restyle(c.find("AI-Assisted Cardiopulmonary Sound Classification"), m_theme,
              "Theme 1 AI-ASSISTED CARDIOPULMONARY SOUND CLASSIFICATION")
    c.restyle(c.find("CNN-BASED DIGITAL AUSCULTATION, SOUND CLASSIFICATION"), m_theme,
              "Theme 2 DIGITAL AUSCULTATION AND CNN-BASED SOUND CLASSIFICATION")
    c.rsub("Theme 3 CNN-BASED", "CNN-BASED DIGITAL AUSCULTATION, SOUND CLASSIFICATION, AND LONGITUDINAL MONITORING",
           "CNN FEATURE FUSION AND RECORDING QUALITY IN RESPIRATORY SOUND CLASSIFICATION",
           "Theme 3 had the same title as the unnumbered essay before it.")
    heart = c.find("Theme 5 Digital Auscultation and Computer-Assisted")
    c.restyle(heart, c.find("Theme 5 LONGITUDINAL"), "Theme 6 DIGITAL AUSCULTATION AND COMPUTER-ASSISTED HEART MURMUR DETECTION")

    # One wording and one format for the eight steps in every theme.
    n = 0
    for p in c.paras():
        t = p.text.strip()
        if len(t) > 60 or not STEP_RE.match(t):
            continue
        key = re.match(r"^\s*(VIII|VII|VI|IV|V|III|II|I)", t).group(1)
        want = STEPS[key]
        if key == "I":
            if t == want and any(r.bold for r in p.runs if r.text.strip()):
                continue
            c.restyle(p, m_intro, want)
        else:
            if t == want and p.style.name == m_step.style.name:
                continue
            c.restyle(p, m_step, want)
        n += 1

    c.sec("Theme 6 (heart sounds)")
    c.move_before("Theme 6 DIGITAL AUSCULTATION AND COMPUTER-ASSISTED", "Theoretical Framework", "Synthesis",
                  "The heart theme came after the Synthesis; it now comes before it, so the Synthesis covers every theme.")

    c.sec("Theme 1")
    c.sub("For the cardiac component, Chen et al. (2024)",
          "If Ausculta includes cardiac classification, a suitable cardiac dataset, a clearly defined set of sound categories, and a "
          "separate evaluation procedure will be necessary.",
          "Resondi's cardiac component accordingly used its own dataset (CirCor DigiScope), its own outputs (heart-sound timing, "
          "heart rate, and murmur presence), and a separate evaluation.",
          "The heart component was built; it is no longer an “if”.")

    c.sec("Theme 3")
    shehab = c.find("Shehab et al. (2024), in their study entitled")
    c.new_para(shehab._p, shehab, [(
        "Tariq et al. (2022), in their study Feature-Based Fusion Using CNN for Lung and Heart Sound Classification, converted each "
        "recording into three representations, mel-frequency cepstral coefficients (MFCCs), a spectrogram, and a chromagram, "
        "processed each with its own convolutional branch, and joined the three branches before classification. Their design is the "
        "basis of Resondi's lung model, which uses the same three representations, one CNN branch each, and a fusion layer that "
        "outputs four sound classes. Their reported accuracy is not directly comparable with this study's results, because studies on "
        "ICBHI often classify the patient's diagnosis rather than the sound of each breath and divide the data at random rather than "
        "by patient.", False)],
        "The source of Resondi's fusion design was never cited in Chapter 2.")
    c.rep("The respiratory classification component will use audio preprocessing and a CNN fusion architecture to analyze",
          "The respiratory classification component used audio preprocessing and a three-branch CNN fusion architecture (MFCC, "
          "spectrogram, and chromagram) to classify four sound categories: normal (healthy), wheezing, crackles, and wheezing with "
          "crackles. The ICBHI 2017 Respiratory Sound Database served as the primary reference dataset, and the SJTU Paediatric "
          "Respiratory Sound Database (SPRSound; Zhang et al., 2022) was added so that the model also learned from children. "
          "Performance was assessed using balanced accuracy, accuracy, precision, sensitivity, specificity, F1-score, and a confusion "
          "matrix, with the data divided by patient, and the effect of added noise on classification was examined.",
          "States what was built and how it was tested.")

    c.sec("Synthesis")
    c.sub("The reviewed literature begins with the concept",
          "The literature is organized into four major topic areas: CNN-based respiratory sound classification and feature fusion, "
          "recording quality assessment and model validation, practitioner-assisted assessment, and longitudinal respiratory sound monitoring.",
          "The literature is organized into five major topic areas: CNN-based respiratory sound classification and feature fusion, "
          "recording quality assessment and model validation, practitioner-assisted assessment, longitudinal respiratory sound "
          "monitoring, and computer-assisted heart sound analysis.", "The Synthesis left out the heart theme.")
    c.sub("The reviewed literature begins with the concept", "a proposed intelligent respiratory auscultation",
          "an intelligent cardiopulmonary auscultation", "Lung and heart.")
    theory = c.find("Theoretical Discussion and Integration With")
    prev = theory._p.getprevious()
    m_sub = c.find("Longitudinal Respiratory Sound Monitoring")
    m_body = c.find("The fourth topic concerns longitudinal monitoring")
    h = c.new_para(prev, m_sub, [("Computer-Assisted Heart Sound Analysis", False)], "Synthesis of the heart theme.")
    c.new_para(h._p, m_body, [(
        "The fifth topic concerns heart sounds. Oliveira et al. (2022) and the George B. Moody PhysioNet Challenge 2022 show that "
        "annotated phonocardiogram recordings and a shared evaluation framework allow murmur detection algorithms to be measured "
        "against reference labels, and Tariq et al. (2022) applied the same feature-fusion approach to heart sounds as to lung sounds. "
        "The literature also cautions that detecting a murmur is not diagnosing a cardiovascular condition, and that results on a "
        "public dataset, which for CirCor DigiScope is mostly children, may not hold for a different device or population. For "
        "Resondi, the CirCor DigiScope dataset was used to train and test two heart-sound models, one that times the first and second "
        "heart sounds and estimates heart rate and one that flags a murmur, and both were evaluated on patients they had not heard in "
        "training. Their performance on Resondi heart recordings remains to be tested.", False)], "Synthesis of the heart theme.")
    c.rep("The proposed workflow begins with respiratory sound acquisition",
          "The workflow begins with sound acquisition through the ESP32-based smart stethoscope at fixed anatomical sites. The "
          "recording is then assessed for quality before being processed by the analysis models. The lung model was developed and "
          "evaluated using the ICBHI 2017 Respiratory Sound Database and SPRSound, with its four sound categories taken from the "
          "crackle and wheeze annotations of each breathing cycle, and the heart models using the CirCor DigiScope dataset. The "
          "application organizes recordings by date and anatomical location, displays the analysis results, and routes them for "
          "practitioner review. Model performance was assessed using classification metrics, while recording quality, usability, and "
          "acceptance were evaluated as separate aspects of the prototype. The effect of noise on classification was tested at "
          "the 0.05 level of significance. This integrated approach connects the theoretical principles in the literature with the specific functions "
          "and evaluation procedures of Resondi.",
          "It said “Raspberry Pi-based hardware”; the device is built on an ESP32. Also removed “if hypothesis testing is included”.")
    c.sub("Despite progress in respiratory sound classification",
          "Ausculta will investigate the performance of its respiratory sound classification model, assess recording quality and "
          "application usability, and examine whether its recording-management workflow can support organized review over time.",
          "This study investigated the performance of Resondi's lung and heart sound models, assessed recording quality and "
          "application usability, and examined whether its recording-management workflow can support organized review over time.",
          "Past tense; heart models included.")

    c.sec("Whole chapter")
    c.global_sub([("The researcher believes", "The researchers believe"),
                  ("The researcher also believes", "The researchers also believe"),
                  ("the researcher maintains", "the researchers maintain"),
                  ("the researcher must", "the researchers must"),
                  ("the researcher focuses", "the researchers focus"),
                  ("the researcher can", "the researchers can"),
                  ("researcher’s position", "researchers’ position"),
                  ("the researcher will", "the researchers will"),
                  ("allows the researcher to", "allows the researchers to"),
                  ("the researcher focuses", "the researchers focus")],
                 "The study has more than one researcher.")

    c.sec("Theoretical Framework")
    c.delete_range("In order to assess the level of knowledge", "Research Paradigm",
                   "This framework (cybersecurity at Makati City Hall: Amit 2016, Cybermeter, NIST, and Figures 1–3) came from "
                   "another paper, and the note “MAKE SURE ALL LITERATURES ARE PROPERLY CITED AND ELABORATED.” was still in the text.")
    head = c.find("Theoretical Framework")
    model = c.find("The research framework will be based")
    anchor = head._p
    for segs in FRAMEWORK:
        anchor = c.new_para(anchor, model, segs, "New framework for this study.")._p

    c.sec("Research Paradigm")
    c.rsub("The research framework will be based", "will be based on the proposed", "is based on the", "Tense.")
    c.rsub("Figure 4. ", "Figure 4.", "Figure 2.", "Figures 1–3 of this chapter were removed with the old framework.")
    for pre, text in IPO.items():
        c.rep(pre, text, "Corrected to the study as carried out: seven lung sites (not six), 27 respondents (not thirty plus "
              "three), MFCC + spectrogram + chromagram fusion (not a Mel-spectrogram), no paired t-test, McNemar only for the noise test.")

    c.sec("Definition of Terms")
    c.sub("Internet of Things (IoT) –",
          "In this study, it allows Resondi to support wireless data transmission between the device and its connected application.",
          "In this study, it refers to the Resondi device recording sounds and passing them to the web platform that stores and "
          "analyzes them; there is no automatic link from the device to the platform yet.", "What exists today.")
    c.sub("Microphone –", "In this study, it is used to capture heart and lung sounds during the auscultation process.",
          "In this study, an electret microphone on a MAX4466 preamplifier captured heart and lung sounds in the evaluated build.",
          "Names the microphone used.")
    c.sub("Wireless Data Transmission –",
          "In this study, it allows Resondi to transmit recorded data to its connected application through supported wireless "
          "communication technology.",
          "In this study, the evaluated device sent recordings to a phone by Bluetooth Low Energy, and the revised device (version "
          "2.0) serves them over its own Wi-Fi network for upload to the platform.", "What exists today.")
    for after, text in TERMS:
        p = c.find(after)
        c.add_after(p, text, "Term used in Chapters 3 and 4 that was not defined.")

    import c2_tense
    c2_tense.apply(c)
