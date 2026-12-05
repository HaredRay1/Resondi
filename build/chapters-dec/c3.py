"""Chapter 3 (Drive file RESONDI - C3.docx, edited 12 Nov 2026)."""
from engine2 import TITLE

TENSE = "The study is finished, so what was done is in the past tense."
FACTS = "Facts from the final IMRaD and research plan."


def apply(c):
    c.sec("Opening")
    c.sub("This chapter presents the research design",
          "It also includes ethical considerations when dealing with human participants and hazardous activities.",
          "It also includes the ethical considerations observed with human participants.",
          "The chapter had no section on hazardous activities. Add one only if you describe precautions you actually took.")

    c.sec("Research Design")
    c.rep("This study will employ a developmental research design",
          f"This study employed a developmental research design with quantitative evaluation to develop and assess {TITLE}. The "
          "developmental component covered the design, assembly, and integration of the electronic stethoscope, the ESP32-based "
          "device, the companion monitoring platform, the audio-processing pipeline, and the artificial intelligence (AI) models. The "
          "evaluative component assessed the prototype's recording quality, operational performance, classification performance, and "
          "end-user acceptance. Escudero-Mancebo et al. (2023) found that engineering design research uses a wide range of research approaches "
          "and data-collection methods, which supports a design that combines prototype development with systematic technical "
          "evaluation.", TENSE + " Approved title.")
    c.rep("The research procedures will be organized",
          "The research procedures were organized according to the study's research questions. First, the researchers developed and "
          "documented the prototype's electronic and software components, including its hardware specifications, platform functions, "
          "Bluetooth Low Energy (BLE) connectivity, recording operations, preprocessing procedures, and classification. The duration of "
          "each operation was measured to describe the system's response time.", TENSE)
    c.rep("Second, the recording quality",
          "Second, the recording quality of sounds acquired with the Resondi prototype was evaluated in terms of signal strength, "
          "clarity, and ambient noise. Mean signal strength was compared with that of a conventional acoustic stethoscope recorded under "
          "the same conditions, and recordings were rated for clarity by three qualified healthcare professionals.", TENSE + " " + FACTS)
    c.rep("Third, the CNN-based classification model",
          "Third, the lung sound classifier was developed and evaluated on public reference data, the ICBHI 2017 Respiratory Sound "
          "Database and the SJTU Paediatric Respiratory Sound Database (SPRSound). Its performance was assessed with balanced accuracy, "
          "accuracy, precision, sensitivity or recall, specificity, F1-score, Cohen's kappa, and a confusion matrix, with the data "
          "divided by patient so that no test patient was heard in training. Two heart-sound models were developed and evaluated in "
          "the same way on the CirCor DigiScope Phonocardiogram Dataset.", TENSE + " Heart models and SPRSound added; " + FACTS)
    c.rep("Fourth, the researchers will conduct noise-robustness",
          "Fourth, noise robustness was tested by adding Gaussian noise to the test recordings at signal-to-noise ratios of 20, 10, and "
          "5 dB and classifying the same cycles again, with the original reference labels retained. This approach is supported by "
          "Zulfiqar et al. (2021), who investigated abnormal respiratory-sound classification using deep convolutional neural networks "
          "and artificial noise addition. Recordings made with the Resondi device were evaluated separately for recording quality and "
          "operation, because none had an independent clinician-assigned label.", TENSE + " " + FACTS)
    c.rep("Fifth, the researchers will assess end-user acceptance",
          "Fifth, end-user acceptance was assessed with a five-point Likert-scale questionnaire adapted from the Unified Theory of "
          "Acceptance and Use of Technology (UTAUT; Venkatesh et al., 2003), covering performance expectancy, effort expectancy, social "
          "influence, and facilitating conditions. Responses were summarized using frequencies, percentages, weighted means, and "
          "standard deviations.",
          TENSE + " The questionnaire was UTAUT-based; it had no items on instructional support, so they are no longer described.")
    c.rep("The system's longitudinal-monitoring",
          "The longitudinal-monitoring and rehabilitation-support functions were evaluated as features implemented and demonstrated in "
          "the application. Because no participant was recorded repeatedly over time and no supervised rehabilitation trial was "
          "conducted, they are reported as prototype capabilities, not as evidence of improved clinical outcomes. Likewise, the "
          "AI-generated classifications are treated as computational outputs for research and monitoring support, not as independent "
          "medical diagnoses.", TENSE)
    c.rep("Overall, the selected research design",
          "Overall, the selected research design was appropriate because the study aimed to develop a working technology prototype and "
          "systematically evaluate its technical performance and user acceptance. It allowed the researchers to document the "
          "development process, measure the system's performance under defined conditions, and identify areas for improvement without "
          "claiming clinical diagnostic accuracy or rehabilitation effectiveness beyond the scope of the actual testing.", TENSE)

    c.sec("Research Participants")
    c.rep("The human participants of the study will consist",
          "The human participants of the study were 27 end-user respondents in Puerto Princesa City: 13 patients, 13 general "
          "respondents, and one health practitioner. They evaluated the acceptance of the Resondi prototype. In addition, three patients "
          "were recorded at a private hospital under the guidance and direct supervision of an attending physician; the study's records "
          "do not show whether all three are among the 27 survey respondents.", "The real participants. " + FACTS)
    c.rep("The study population will therefore include",
          "Three physicians, a pulmonologist, a pediatric pulmonologist, and a pediatrician, reviewed the reference sound samples and "
          "their labels, and two physicians rated the prototype on the study's instrument validation form on 29 and 31 August 2026.",
          "It said the number of participants “must be established … and reported in the final manuscript”. " + FACTS)
    c.rep("The researchers will use purposive sampling",
          "The respondents were recruited by convenience sampling. Eligible participants were aged 18 or over, willing to participate, "
          "and able to understand the instructions and the questionnaire after an orientation to the prototype. No minors were "
          "enrolled, as required by the school's Institutional Review Board.",
          "The IMRaD says convenience sampling, not purposive; the IRB allowed adults only.")
    c.rep("Participants will be excluded",
          "Participants were excluded if they did not meet the eligibility criteria, declined to participate, or withdrew before "
          "completing the evaluation. Individuals who did not give written informed consent were not included.", TENSE)
    c.rep("Before data collection, the researchers will explain",
          "Before data collection, the researchers explained the study's purpose, procedures, potential risks, and limitations to "
          "eligible participants. Participation was voluntary, and participants could decline or withdraw at any time. Survey responses "
          "and recordings were handled confidentially, stored without direct identifiers, and accessed only by members of the research team.",
          TENSE)
    c.rep("The participant selection process",
          "Because the respondents were not randomly selected, the findings describe this group and are not generalized to all "
          "patients, health professionals, or potential users.", TENSE)

    c.sec("Samples and Sampling Techniques")
    c.rep("In addition to human participants",
          "In addition to human participants, the study used digital audio recordings as non-human research samples for model "
          "development and technical evaluation. The primary lung reference sample was the ICBHI 2017 Respiratory Sound Database, which "
          "contains 920 annotated recordings from 126 patients and 6,898 breathing cycles (Rocha et al., 2019). The SJTU Paediatric "
          "Respiratory Sound Database (SPRSound; Zhang et al., 2022), recorded from children, was added to training.", TENSE + " " + FACTS)
    c.rep("The study will employ purposive sampling of digital",
          "Each annotated ICBHI breathing cycle carries its own crackle and wheeze flags, and these were mapped to the four sound "
          "categories of the study: Healthy, Crackles, Wheezing, and Wheezing with Crackles. All 6,898 cycles were used.", FACTS)
    c.rep("The dataset will be divided into training, validation",
          "The ICBHI patients were divided into training, validation, and test sets of 65, 30, and 31 patients, balanced for sound "
          "labels and recording device, so that recordings from the same patient never appeared in more than one set. The models were "
          "also evaluated by five-fold cross-validation across all 126 patients, in which every patient was classified by a model that "
          "had not heard that patient. The 230 SPRSound test children were held out from training.",
          "This sentence was cut off (“divided into training, validation”).")
    c.rep(". Where feasible, the division",
          "The original model, built in Edge Impulse before this rebuild, was not divided by patient: overlapping segments of the same "
          "patient's audio fell on both sides of the split, so its scores are inflated and are not reported as evidence of performance.",
          "The split by subject was not done for the original model; disclosed, as in the IMRaD.")
    c.rep("For noise-robustness testing, clean reference",
          "For noise-robustness testing, Gaussian noise was added to the test recordings at signal-to-noise ratios of 20, 10, and 5 dB. "
          "Each contaminated recording kept the reference label of its original, so classification under clean and noisy conditions "
          "could be compared on the same cycles without treating an altered recording as a new subject.", TENSE + " " + FACTS)
    c.rep("Locally acquired recordings obtained through",
          "Recordings made with the Resondi prototype formed a separate set of technical evaluation samples. Fifteen field recordings "
          "classified by the original model were compared with reference labels, and the rebuilt classifier was later run on the 45 "
          "lung recordings stored in the application that had audio, 33 of them made with the Resondi device. Device recordings were "
          "not combined with the public datasets, because differences in recording devices and conditions affect model performance.",
          TENSE + " " + FACTS)
    c.rep("If cardiac-sound classification is included",
          "For heart sounds, the CirCor DigiScope Phonocardiogram Dataset (Oliveira et al., 2022), recorded from children and "
          "adolescents in Brazil, was divided by patient into training, validation, and test sets, with 189 test patients. Twenty-five "
          "CirCor recordings were also drawn at random for a blinded review by a cardiologist to check the dataset's labels; that review "
          "had not been returned when the models were trained.", "Heart sounds were included; no longer an “if”. " + FACTS)

    c.sec("Research Instrument/ Materials")
    c.rep("The study will utilize technical testing instruments",
          "The study used technical testing instruments, software-based evaluation tools, a structured questionnaire, and electronic "
          "equipment to develop and evaluate Resondi. The primary instrument was the Resondi prototype as built for the field "
          "evaluation: an acoustic stethoscope chest piece and silicone tubing joined to an electret microphone on a MAX4466 "
          "preamplifier, an ESP32 microcontroller, Bluetooth Low Energy communication, MicroSD storage, a 20 × 4 character LCD, and a "
          "10,000 mAh power bank in a 3D-printed polylactic acid (PLA) casing, together with the companion monitoring platform. The "
          "application guided recording at seven lung sites and five cardiac sites. The device was later revised as version 2.0, with "
          "an INMP441 digital MEMS microphone and a Wi-Fi access point in place of Bluetooth; version 2.0 was not used in this evaluation.",
          "The tested build is described, with version 2.0 kept separate, as in the IMRaD.")
    c.rep("For recording-quality assessment, a structured evaluation sheet",
          "For recording quality, an evaluation sheet documented signal strength, clarity ratings (good, acceptable, or poor), and "
          "ambient noise in three settings. The lung models were evaluated on ICBHI 2017 and SPRSound and the heart models on CirCor "
          "DigiScope, using the measures named in the research design, on clean recordings and on noise-contaminated copies of the same "
          "recordings. A response-time sheet documented device connection, recording, recording-quality assessment, signal "
          "preprocessing, and classification output.", TENSE)
    c.rep("A structured questionnaire using a five-point",
          "A five-point Likert-scale questionnaire adapted from UTAUT (Venkatesh et al., 2003) assessed end-user acceptance through "
          "performance expectancy, effort expectancy, social influence, and facilitating conditions, with a further group of items on "
          "whether conformity with recognized medical-device standards would influence use. The questionnaire did not include items on "
          "durability. The materials "
          "also included a computer for software development and data analysis, and standardized data sheets.",
          "The questionnaire as used; " + FACTS)
    c.rep("To establish the validity of the research instruments",
          "To establish validity, two physicians rated the prototype on the study's instrument validation form on 29 and 31 August "
          "2026 for relevance, functionality, performance and usability, accessibility, and reliability, and, as practitioners, for "
          "clinical relevance, clinical appropriateness, information clarity, patient safety, and clinical usefulness. The reliability "
          "of each multi-item questionnaire construct was estimated with Cronbach's alpha. Technical reliability was supported by "
          "measuring each operation under consistent conditions and documenting the equipment, software settings, and procedures used.",
          "What was done for validity and reliability; " + FACTS)
    c.delete_range("Ensuring validity", "Data Gathering Procedures",
                   "The Trustworthiness section (Lincoln and Guba; interviews and focus groups with students who experienced body "
                   "shaming) came from a qualitative study. This study conducted no interviews.")

    c.sec("Data Gathering Procedures")
    c.rep("The procedures employed by the researchers", "The procedures employed by the researchers are outlined in Figure 3.",
          "The diagram was never referred to by its number.")
    c.rep("The data gathering procedures will be conducted",
          f"The data gathering procedures were conducted systematically to collect the information needed to develop and evaluate "
          f"{TITLE}. All data were recorded using standardized evaluation sheets and electronic spreadsheets.", TENSE + " Approved title.")
    c.rep("The researchers will obtain respiratory-sound recordings",
          "The researchers obtained lung sound recordings from the ICBHI 2017 Respiratory Sound Database and SPRSound and heart sound "
          "recordings from the CirCor DigiScope Phonocardiogram Dataset. The recordings were examined for their annotations, sound "
          "categories, and suitability, labelled for the lung model from each breathing cycle's crackle and wheeze annotations, and "
          "divided by patient into training, validation, and test sets. Three physicians, a pulmonologist, a pediatric pulmonologist, "
          "and a pediatrician, reviewed the respiratory reference samples together with the labels presented to them and certified on "
          "21 August 2026 that they were consistent with recognized respiratory sound characteristics.", TENSE + " " + FACTS)
    c.rep("The researchers will develop the Resondi smart stethoscope",
          "The researchers developed the Resondi smart stethoscope using an ESP32 microcontroller, an acoustic stethoscope chest piece "
          "with silicone tubing, an electret microphone on a MAX4466 preamplifier, MicroSD storage, a 20 × 4 character LCD, and a "
          "10,000 mAh power bank, housed in a 3D-printed PLA casing. The hardware was integrated with the companion monitoring platform "
          "through Bluetooth Low Energy communication and MicroSD storage, and with the audio-processing and AI components. The "
          "development process, hardware specifications, and modifications were recorded on a technical documentation sheet.",
          "It listed a MEMS microphone with a preamplifier; the tested build used an electret microphone on a MAX4466.")
    c.rep("The researchers will test the Resondi prototype",
          "The researchers acquired recordings at seven standardized lung sites, the trachea followed by six lung fields, and at five "
          "cardiac sites, the four valve areas and Erb's point, in a fixed order guided by the application. Each recording was saved as "
          "a 16 kHz WAV file with its anatomical site and time. Recordings from human participants were collected only after consent "
          "was obtained. Before analysis, each recording was assessed where technically possible for background noise, signal "
          "amplitude, duration, clipping, motion artifact, and missing or invalid samples, and rated Good, Acceptable, Poor, or Invalid. "
          "Poor or invalid recordings were recommended for repetition rather than classified.", TENSE + " Sites stated.")
    c.rep("To evaluate the recording quality of Resondi against",
          "Mean signal strength from the device was compared with that of a conventional acoustic stethoscope recorded under the same "
          "conditions, and recordings from both were rated for clarity by three qualified healthcare professionals against "
          "predetermined criteria. The study records did not keep the reference level, the make and model of the conventional "
          "stethoscope, or how its acoustic output was captured, so the two figures were not measured against a common reference and "
          "are reported as indicative margins.", "What was recorded, and what was not, as in the IMRaD.")
    c.rep("The researchers will preprocess eligible",
          "Each recording was resampled to 16 kHz mono and cut into 1-second windows, each band-limited to 100 to 3,900 Hz and "
          "levelled before its features were computed. The lung model computes three representations of each window, MFCCs, a "
          "log-power spectrogram, and a chromagram; each feeds its own CNN branch, and the three branch outputs are joined in a dense "
          "layer with a softmax over the four sound classes. A single-branch MFCC network was trained for comparison. For heart sounds, "
          "a CNN with a bidirectional GRU layer times the first and second heart sounds and estimates heart rate, and a one-dimensional "
          "CNN detects murmurs. The models were trained in Python with PyTorch and placed in the Resondi application, where they run "
          "in the browser.", "The real pipeline and models; " + FACTS)
    c.rep("To determine the effect of noise",
          "To determine the effect of noise, Gaussian noise was added to every test window at signal-to-noise ratios of 20, 10, and 5 "
          "dB, and the same 1,051 cycles of the 31 ICBHI test patients were classified again by the single-branch MFCC network chosen on "
          "11 November 2026. The original reference labels were kept for both conditions, and correct and incorrect classifications "
          "were compared.", TENSE + " " + FACTS)
    c.rep("The researchers will conduct repeated trials",
          "The researchers measured the duration of each operation of the Resondi system: device connection, sound recording, "
          "recording-quality assessment, signal preprocessing, and classification output. The results were summarized to describe the "
          "system's response time. The rebuilt classifier's time per recording was also measured in the application.", TENSE)
    c.rep("The researchers will test the platform's ability",
          "The researchers checked that the platform stores and retrieves monitoring records, shows the two most recent recordings "
          "from the same anatomical site side by side, plots a four-week trend, generates exercise plans that a practitioner with the "
          "matching specialization must approve before a patient can start them, and lets a practitioner confirm, modify, or reject "
          "each result. Because no participant was recorded repeatedly and no rehabilitation outcome was recorded, these procedures "
          "show what the application does, not its clinical effectiveness.", TENSE + " " + FACTS)
    c.rep("After the prototype and its applicable functions",
          "After the prototype was demonstrated, the 27 respondents evaluated it with the five-point Likert-scale UTAUT questionnaire. "
          "The purpose, functions, limitations, and research-only nature of the prototype were explained first. Participation was "
          "voluntary, and responses were collected confidentially.", TENSE)
    c.rep("After data collection, the researchers will review",
          "After data collection, the researchers reviewed the evaluation sheets, recording metadata, performance logs, model "
          "predictions, and questionnaire responses for completeness and consistency. Recordings were stored without direct patient "
          "identifiers, and reference labels were kept separate from AI predictions. Quantitative results were organized into "
          "electronic spreadsheets for statistical analysis.", TENSE)

    c.sec("Data Analysis")
    c.rep("The data analyses employed by the researchers", "The data analyses employed by the researchers are outlined in Figure 4.",
          "The diagram was never referred to by its number.")
    why = ("The Data Analysis section came from another paper (propagating the plant Ardisia squamulosa). Written from the "
           "analysis actually performed, as in the IMRaD.")
    c.replace_textbox("Morphological Characterization", "Descriptive Statistics", why)
    c.replace_textbox("Survival and Propagation Success", "Classification Agreement", why)
    c.replace_textbox("Comparative Testing of Treatments (if applicable)", "Model Performance", why)
    c.replace_textbox("Qualitative Observations", "Hypothesis Testing", why)
    c.replace_textbox("Overall Data Management", "End-User Acceptance", why)
    c.head_body("Morphological Characterization", "Descriptive Statistics",
                "Mean, standard deviation, frequency, and percentage were used to summarize signal strength, ambient noise, clarity "
                "ratings, and the response time of each operation. Decibel values were compared by their difference, never as a "
                "ratio, because the decibel scale is logarithmic.", why)
    c.head_body("Survival and Propagation Success", "Classification Agreement",
                "Agreement between the original model and the reference labels on the fifteen field recordings was reported as a "
                "proportion with a 95 percent Wilson score interval and tested against the 25 percent expected by chance across four "
                "classes with an exact one-sided binomial test.", why)
    c.delete_math("The plant survival-rate formula.")
    c.delete("This calculation will provide", "Rest of the plant-propagation analysis.")
    c.head_body("Comparative Testing of Treatments", "Model Performance",
                "The rebuilt lung models were judged primarily by balanced accuracy, the mean of the four per-class recalls, because "
                "healthy cycles make up about half of ICBHI. Plain accuracy, macro-averaged F1-score, per-class recall, Cohen's kappa, "
                "and the confusion matrix were reported alongside it, with 95 percent patient-level bootstrap confidence intervals "
                "(1,000 resamples). The fusion and MFCC networks were compared with a paired patient bootstrap of 5,000 resamples. The "
                "heart models were judged by S1 and S2 detection within 100 ms and the mean absolute error of heart rate for the "
                "timing model, and by sensitivity (the primary measure, with a pre-specified target of 80 percent), specificity, "
                "AUROC, and Cohen's kappa for the murmur detector.", why)
    c.head_body("Qualitative Observations", "Hypothesis Testing",
                "The hypothesis was tested by comparing correct and incorrect classifications of the same cycles before and after "
                "noise was added, using McNemar's exact test with Holm adjustment at the 0.05 level of significance.", why)
    c.head_body("Overall Data Management", "End-User Acceptance",
                "Weighted mean and standard deviation were computed for each UTAUT construct and interpreted against the five-point "
                "Likert scale, and internal consistency was estimated with Cronbach's alpha. Items with a yes, no, or maybe format "
                "were reported as frequencies. Model training and the bootstrap analyses were run in Python 3 with NumPy, SciPy, and "
                "PyTorch; all other statistics were produced with jamovi 2.7 running in R 4.6.", why)
    c.delete_range("EXAMPLE 2", "Ethical Considerations",
                   "A second template example (data analysis for interviews, with the note “(Discuss thoroughly)”). This study "
                   "conducted no interviews.")

    c.sec("Ethical Considerations")
    c.rep("In order to address ethical considerations",
          "The study was reviewed before any data were collected. The school's Institutional Review Board, a three-member panel of a "
          "registered nurse, an educator, and the school administrator, approved it after full committee review on 16 July 2026 as "
          "minimal risk, with written informed consent required from participants aged 18 or over and no minors enrolled. The school's "
          # 5 Dec 2026 (user): "our adviser name is John Lemuel J. Noche", "ms bautista stays": both advisers, as in the IMRaD.
          "Scientific Review Committee approved the research plan on 17 July 2026. The study was conducted under the supervision of "
          "the research advisers, John Lemuel J. Noche and Genelyn O. Bautista. Participation was voluntary, written consent forms and data recording sheets were used, and the "
          "purpose and stated limitations of the system were explained before any recording was made or any survey administered. "
          "Resondi was presented as a research prototype and decision-support platform rather than an independent diagnostic device, "
          "and AI-generated results remained subject to professional interpretation. This was review at school level under the science "
          "fair rules, not review by a hospital or university research ethics committee; the clinical validation planned for the next "
          "phase will seek that review before it begins.", "The approvals that were obtained, from the IMRaD.")
    c.rep("The study will involve appropriate prospective",
          "Survey respondents assessed the system after its objectives, procedures, and limitations were explained. Informed consent "
          "was obtained, and participants could decline any question or withdraw without penalty. Recordings of the three hospital "
          "patients were obtained under the guidance and direct supervision of an attending physician, who reviewed the procedure and "
          "consented to it. Lung sound recordings are sensitive personal information under Republic Act No. 10173, the Data Privacy "
          "Act of 2012; they were stored without direct patient identifiers, and research exports exclude personally identifiable "
          "information. Resondi does not independently diagnose diseases, and AI classifications are kept distinct from "
          "interpretations made by medical practitioners.", TENSE + " Adds the physician supervision and the Data Privacy Act.")


def fix_procedure_diagram(c):
    """Figure 3 (schematic of procedures) and the matching sub-headings: user, 4 Dec 2026 ("fix the procedure
    diagram"). Adds the step that ran the models on stored device recordings, names the model step for what was done
    (training and evaluation of the lung and heart models), and calls the longitudinal step a functional check,
    since it was not tested with users."""
    c.sec("Figure 3 (procedures)")
    why = "Figure 3 now matches the procedures actually carried out."
    renames = [
        ("Audio Preprocessing and CNN-Fusion Model Evaluation", "Audio Preprocessing, Model Training, and Evaluation"),
        ("Longitudinal Monitoring and Practitioner Review Testing", "Longitudinal Monitoring and Practitioner Review Check"),
        ("End-User Acceptance Testing", "End-User Acceptance Survey"),
    ]
    for old, new in renames:
        for _ in (0, 1):                         # first the box in Figure 3, then the sub-heading below it
            p = c.find(old, 0)
            c.set_plain(p, (" " if p.text.startswith(" ") else "") + new)
            c.log.append((c.section, "Revised", old, new, why))
    box = c.find("Noise-Robustness Testing", 0)
    arrow = box._p.getnext()
    arrow_p = [p for p in c.paras() if p._p is arrow][0]
    new_box = c.new_para(arrow, box, [("Model Run on Stored Device Recordings", True)], why)
    c.new_para(new_box._p, arrow_p, [("▼", True)], why)
    head = c.find("Noise-Robustness Testing", 1)
    body = c.find("To determine the effect of noise")
    h = c.new_para(body._p, head, [("Model Run on Stored Device Recordings", False)], why)
    c.new_para(h._p, body, [(
        "After the fusion network was placed in the Resondi application, the published application was run, read-only, "
        "on every lung recording stored in it that had audio: 45 recordings, 33 of them made with the Resondi device (26 "
        "unique). For each recording, the score of each class and the chosen class were recorded with the application's "
        "own analysis function, and no result was saved to any patient record. Because none of these recordings has a "
        "reference label, this step measured whether the network runs on device audio and how clearly it separates the "
        "classes, not whether its classifications are correct.", False)], why)
