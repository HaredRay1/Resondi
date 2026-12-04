"""Chapter 1 (Drive file RESONDI - C1.docx, edited 12 Nov 2026)."""
from engine2 import TITLE

TENSE = "The study is finished, so what was done is in the past tense."

RQS = [
    "What is the quality of cardiopulmonary sound recordings captured using Resondi in terms of signal quality, clarity, and noise level?",
    "What are the specifications of the Resondi Smart Stethoscope in terms of design, components, and cost?",
    "What are the specifications of the Resondi Cardiopulmonary Monitoring Platform in terms of user interface, system architecture, role-based access, and data management?",
    "What are the specifications of the Resondi cardiopulmonary sound analysis system in terms of audio preprocessing method, feature representations, CNN branch architecture, and feature-fusion architecture?",
    "What is the response time of the Resondi system in terms of smart-stethoscope connection, sound recording, recording-quality assessment, signal preprocessing, and classification output?",
    "Is there a significant difference in the classification performance of the CNN-fusion model between clean and noise-contaminated cardiopulmonary sound recordings?",
    "What is the level of acceptance of end users toward Resondi in terms of user-friendliness, usability, durability, functionality, and perceived usefulness for community-based monitoring?",
    "How can Resondi support longitudinal cardiopulmonary monitoring and practitioner-supervised rehabilitation through repeated sound recordings, comparison of monitoring records, AI-assisted summaries, and practitioner-approved recommendations?",
]


def apply(c):
    c.sec("Introduction")
    c.rep("Cardiopulmonary health is vital",
          "Cardiopulmonary health is vital to human well-being because the respiratory and cardiovascular systems work together to "
          "deliver oxygen and maintain blood circulation throughout the body. As researchers, we believe that incorporating digital "
          "auscultation and artificial intelligence (AI) into a structured monitoring platform can help improve the consistency, "
          "accessibility, and organization of cardiopulmonary sound assessment. Although conventional stethoscopes continue to be "
          "valuable tools for healthcare professionals, the interpretation of heart and lung sounds can be influenced by recording "
          "conditions, stethoscope placement, background noise, and variations in auditory interpretation. Moreover, recording findings "
          "without standardized audio documentation may restrict comparisons between repeated assessments. Accordingly, this study "
          f"developed {TITLE}, integrating an ESP32-based smart stethoscope, standardized sound recording at fixed anatomical sites, "
          "recording-quality evaluation, convolutional neural network (CNN) feature fusion, longitudinal monitoring, and "
          "medical-practitioner supervision. The researchers sought to create a functional research prototype that facilitates organized "
          "cardiopulmonary sound assessment without replacing professional medical evaluation or operating as an autonomous diagnostic system.",
          "Title changed to the one in the approved research plan and the IMRaD; " + TENSE)
    c.rsub("Progress in artificial intelligence", "Resondi will aim to address", "Resondi aimed to address", TENSE)
    c.sub("Worldwide, respiratory and cardiovascular",
          "electronic stethoscopes have made it possible to record and transmit heart and lung sounds for subsequent analysis "
          "and professional review (Leng et al., 2015).",
          "electronic stethoscopes have made it possible to record and transmit heart sounds for subsequent analysis and "
          "professional review (Leng et al., 2015), and digital stethoscopes allow respiratory sounds to be stored and shared "
          "(Huang et al., 2023).",
          "Checked 4 Dec: Leng et al. (2015) is about heart sounds and notes no benefit for breath sounds; Huang et al. (2023) "
          "supports the lung-sound part.")
    c.rep("In the Philippines, respiratory health",
          "In the Philippines, heart and lung disease remain leading public health concerns. Of 701,884 deaths registered in 2024, "
          "ischaemic heart disease led all causes at 19.1 percent (134,074 deaths), and pneumonia ranked fourth at 6.7 percent (47,260 "
          "deaths); together the two accounted for 25.8 percent of registered deaths (Philippine Statistics Authority [PSA], 2026). These "
          "figures emphasize the ongoing need for proper heart and lung assessment and continuous management. The study took place in "
          "Puerto Princesa City, Palawan, with Puerto Princesa City National Science High School serving as the research institution for "
          "the development and evaluation of Resondi. The project involved designing an ESP32-based smart stethoscope and an "
          "accompanying monitoring platform to support guided lung and heart auscultation, audio recording, quality assessment, "
          "AI-assisted analysis, and the comparison of monitoring records over time.",
          "Added the heart statistic (the title says cardiopulmonary) from PSA 2025, as in the research plan. Removed the PCHRD 8.7% "
          "asthma figure, which is in neither final paper; restore it only with its source. Removed two sentences about “the research "
          "plan” lacking local statistics, which read like a reviewer's comment.")
    c.rep("Despite advances in digital stethoscopes",
          "Despite advances in digital stethoscopes, respiratory sound databases, and AI-assisted classification, a research gap "
          "persists in determining how effectively an integrated prototype performs in standardized sound acquisition, recording-quality "
          "control, CNN fusion-based classification, longitudinal monitoring, and practitioner-supervised review. To address this gap, "
          "the study developed and evaluated Resondi by integrating an ESP32-based smart stethoscope that stores recordings on a MicroSD "
          "card and transfers them wirelessly, guided auscultation at seven lung sites and five cardiac sites, audio preprocessing, CNN "
          "fusion-based lung sound analysis, heart sound analysis, longitudinal comparison, and a medical-practitioner review workflow. "
          "The classifier was assessed on clean and noise-contaminated recordings, the device's recordings were compared with "
          "reference-dataset recordings and with those of a conventional stethoscope, and the system's response time, functionality, and "
          "end-user acceptance were evaluated. These assessments matter because inconsistent recording quality or lower classification "
          "performance could compromise the reliability of monitoring information. Ultimately, the study aimed to produce a functional "
          "research prototype that supports structured cardiopulmonary sound monitoring and rehabilitation-support workflows under "
          "professional supervision. By evaluating the integrated system and identifying its technical limitations, the research "
          "contributes to AI-assisted auscultation technology while preserving the essential role of qualified healthcare professionals "
          "in interpreting findings and making clinical decisions.",
          TENSE + " Seven lung and five cardiac sites stated, as in both final papers.")

    c.sec("Statement of the Problem")
    c.rep("This study aims to develop and evaluate", f"This study aimed to develop and evaluate {TITLE}.",
          "Used the approved title; the old line named a different, lung-only title.")
    c.rep("Specifically, this study seeks", "Specifically, this study sought to answer the following questions:", TENSE)
    olds = ["1. What is the quality of respiratory", "2. What are the technical specifications", "3. What is the performance of the CNN",
            "4. How does the classification performance", "5. How do the recording quality"]
    why = ("Replaced the five lung-only questions with the research questions of the approved research plan that the data "
           "could answer, as in the IMRaD (user, 4 Dec: the three that could not be answered were removed).")
    last = None
    for i, pre in enumerate(olds):
        last = c.rep(pre, f"{i + 1}. {RQS[i]}", why)
    for i in range(5, len(RQS)):
        last = c.add_after(last, f"{i + 1}. {RQS[i]}", why)
    c.add_after(last, "The research plan also asked whether classification differs between reference-dataset recordings and "
                "Resondi device recordings, whether recording quality differs between a conventional stethoscope and Resondi, "
                "and which instructional support end users prefer. The data gathered could not answer these questions, so they "
                "are not part of this study's results and are left to the next phase.",
                "States what was removed, as the IMRaD does.")

    c.sec("Null Hypotheses")
    c.rsub("Null Hypotheses", "Null Hypotheses", "Null Hypothesis", "Only one hypothesis remains.")
    c.rep("The researchers hypothesize at an alpha",
          "Research Question 6 was tested through the following null hypothesis at the 0.05 level of significance:",
          "Links the hypothesis to the research question that tests it.")
    c.rsub("1.H₀", "1.H₀", "H₀", "Only one hypothesis remains.")
    why_h = "Hypotheses 2 and 3 belonged to the removed questions (user, 4 Dec); the data kept could not test them."
    c.delete("2.H₀", why_h)
    c.delete("H₁ (Alternative Hypothesis): There is a significant difference between the classification performance obtained", why_h)
    c.delete("3.H₀", why_h)
    c.delete("H₁ (Alternative Hypothesis): There is a significant difference between the recording quality", why_h)

    c.sec("Scope and Delimitation")
    c.rep("Problem. This study is entitled",
          f"Problem. This study is entitled “{TITLE}.” It developed and evaluated Resondi, an ESP32-based smart stethoscope integrated "
          "with a web-based monitoring application that records, stores, and analyzes lung and heart sound recordings. The study covered "
          "device development, recording-quality assessment, audio processing, CNN fusion-based lung sound classification, heart sound "
          "analysis, longitudinal recording, healthcare practitioner review, end-user acceptability, and application functionality. Lung "
          "sounds were recorded at seven standardized sites (six lung fields and the trachea) and classified into four acoustic patterns "
          "only: normal, wheezing, crackles, and wheezing with crackles. Heart sounds were recorded at five sites (the four valve areas "
          "and Erb's point); two heart-sound models, one that times the heart sounds and estimates heart rate and one that detects "
          "murmurs, were trained and tested on a public dataset only and were not tested on Resondi heart recordings. Model performance "
          "was evaluated on publicly available reference datasets, and device recordings were assessed for recording quality and "
          "operation. Resondi does not identify a disease, stage a condition, or produce a diagnosis. Every result is presented to a "
          "practitioner for confirmation, and exercise plans can be started only after a practitioner approves them. Its outputs "
          "supplement, rather than replace, professional medical assessment and guidance.",
          "Approved title; past tense; delimitations from the IMRaD added (four lung classes, heart models untested on the device, "
          "practitioner approval of exercises). “Personal recordings” and “rehabilitation guidance tailored to users' needs” overstated it.")
    c.rep("The map of PuertoPrincesa",
          "The map of Puerto Princesa City National Science High School, Puerto Princesa City, Palawan, is presented in Figure 1. The "
          "study was conducted in Puerto Princesa City at Puerto Princesa City National Science High School and in three recording "
          "settings: a quiet room, a hospital ward, and a community area. Three patients were recorded at a private hospital under the "
          "supervision of an attending physician. These settings served as sites for prototype testing and end-user evaluation of the "
          "functionality, performance, and usability of the Resondi smart stethoscope and its application under different noise conditions.",
          "Spelling (“PuertoPrincesa”, “Highschool”); the actual settings replace “local hospitals, and home-based testing environments”.")
    c.rsub("Figure 1. Location of", "Highschool", "High School", "Spelling.")
    c.rep("The study will be conducted from late",
          "The study was conducted from July to November 2026. The school's Institutional Review Board approved the study on 16 July "
          "2026, and the Scientific Review Committee approved the research plan on 17 July 2026. Data were collected from 20 July to 28 "
          "August 2026, covering the development of the Resondi smart stethoscope and its application, prototype testing, practitioner "
          "review, field evaluation, and the end-user acceptance survey. The lung-sound classifier was rebuilt, and the heart-sound "
          "models were trained and tested on public datasets, in November 2026.",
          "“Late September to December” was wrong. Dates from the IMRaD and the research logbook.")
    c.rep("The participants of this study will include",
          "The participants were 27 end-user respondents in Puerto Princesa City (13 patients, 13 general respondents, and one health "
          "practitioner), all aged 18 or over, who evaluated the acceptance of the system. Three patients were recorded at a private "
          "hospital under the supervision of an attending physician. Three physicians, a pulmonologist, a pediatric pulmonologist, and a "
          "pediatrician, reviewed the reference sound labels, and two physicians rated the prototype on the study's instrument validation "
          "form. No minors were enrolled. Publicly available reference datasets, ICBHI 2017 and SPRSound for lung sounds and CirCor "
          "DigiScope for heart sounds, were used to develop and evaluate the sound analysis models.",
          "The real participants, from the IMRaD. No cardiologist has taken part yet, so cardiologists are no longer listed.")

    c.sec("Significance of the Study")
    c.rep("The investigation entitled",
          f"The investigation entitled “{TITLE}” is considered significant to the following stakeholders:",
          "Approved title.")
