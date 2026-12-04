# Resondi manuscript, Chapters 1–5: review and revisions (4 Dec 2026)

**What was checked:** the five Word files in the team's Google Drive, read on 4 Dec 2026:

| Chapter | File in Drive | Last edited |
|---|---|---|
| 1 | RESONDI - C1.docx | 12 Nov |
| 2 | AUSCULTA Chapt-2.docx | 13 Nov |
| 3 | RESONDI - C3.docx | 12 Nov |
| 4 | RESONDI - C4.docx | 3 Dec |
| 5 | RESONDI - C5.docx | 25 Nov |

**Update, 4 Dec (later):** the revisions below were applied to copies of the five files, in the same format: `chapters/drive-revised-2026-12-04/` (change log: `Resondi-Chapters-1-5-Changes-2026-12-04.docx`).

**Update, 4 Dec (latest):** research questions 7, 8 and 10 were removed (user), Chapter 2 is in the past tense, Chapter 3 Figure 3 is fixed, and the citations were checked online with a reference list added; see the change log in `chapters/drive-revised-2026-12-04/`. Google Drive is no longer updated.

**What they were checked against:** the final IMRaD (`Ahnyccas papers/Resondi-IMRaD-Heart-and-Lung-FINAL`) and research plan (`Resondi-Research-Plan-Heart-and-Lung-FINAL`). Every number below comes from those two papers. Nothing in Drive was changed. The revised text below is for the section owners to paste in.

**About the 6 Nov revision.** `chapters/Resondi-Chapter-1/2/3-Revised.docx` (6 Nov) already fixed several of these problems, but the Drive copies never received those fixes. That revision is now partly out of date: it described a lung-only study with an MFCC model. Since then the fusion model and the heart models were built and both final papers cover heart and lung. Use the text in this file, not the 6 Nov copies.

---

## A. The five biggest problems (fix these first)

1. **Chapter 4 belongs to another study.** It is the results of a body-shaming study: ten students' BMI values, their coping habits, and interview quotes. Nothing in it is about Resondi, and "Problem 1" and "Problem 2" repeat the same table. It also holds other students' personal data in a document anyone with the link can open. **Delete all of it**, then write Chapter 4 from Section D below.
2. **Chapter 5 is only the template.** It has the "GUIDELINES", the template examples (coconut husk, mushrooms, Lumbuy-lumbuyan extract) and empty "Problem 1/2/3" lines. Delete all of it, then write Chapter 5 from Section E.
3. **Chapter 2's Theoretical Framework is from another paper.** It covers cybersecurity at Makati City Hall: Amit 2016, the Cybermeter tool, the NIST framework, and its Figures 1–3. The note "MAKE SURE ALL LITERATURES ARE PROPERLY CITED AND ELABORATED." is still in the text. Delete all of it and use the framework in Section B2.
4. **Chapter 3 has text from two other papers.**
   - The "Trustworthiness" section (Lincoln & Guba, interviews and focus groups with students who experienced body shaming) is from a qualitative study. Resondi had no interviews.
   - The whole "Data Analysis" section is about propagating the plant *Ardisia squamulosa*. It includes ANOVA, Tukey's test, and an "EXAMPLE 2: Data Analysis for Interview".
   - Delete both and use Section C.
5. **A find-and-replace broke the word "auscultation".** In Chapters 1 and 3, "Ausculta" was replaced with "Resondi" everywhere, so "auscultation" became **"Resondition"**. For example, "digital Resondition" and "Smart Resondition System". In Word, replace "Resondition" with "auscultation" in both chapters. Then check the capital letters at the start of each sentence. **Chapter 2 was never renamed:** it says "Ausculta" 87 times and "Resondi" only 8 times. Replace "Ausculta" with "Resondi" but **match whole word only**, or "auscultation" will break again.

---

## B. Mistakes across all chapters

| # | Problem | Where | Fix |
|---|---|---|---|
| 1 | **Three different titles.** The Ch1 introduction, scope and significance say "*A CNN Fusion-Based Smart Resondition System for Cardiopulmonary Sound Classification, Longitudinal Monitoring, and Rehabilitation Support*". The Ch1 statement of the problem says "*A CNN-Assisted Resondition Instrument for Lung Sound Monitoring, Longitudinal Tracking, and Rehabilitation-Support System*". | Ch1, Ch3 | The research plan and IMRaD use "**Resondi: An IoT-Based AI-Assisted Auscultation Instrument for Cardiopulmonary Monitoring, Longitudinal Tracking, and Rehabilitation-Support System**". Use that one everywhere, unless your adviser approved a new title. Ch2's definition of "Resondi" already says "IoT-based, AI-assisted auscultation instrument". |
| 2 | **Tense.** Everything is in the future tense ("will develop", "will be conducted"), but the study is finished and Chapters 4–5 report results. | Ch1–3 | Methods and procedures in the past tense: "the researchers developed…", "data were collected…". Keep the present tense for facts and literature. (If your teacher wants Ch1–3 kept as a proposal, ask; the usual rule for a finished manuscript is past tense.) |
| 3 | **Wrong dates.** "The study will be conducted from late September to December." | Ch1 Time Frame | The IRB approved the study on 16 July 2026, the SRC approved the plan on 17 July 2026, and **data were collected from 20 July to 28 August 2026** (research logbook). The model rebuild and heart models were done in November 2026. |
| 4 | **Wrong hardware.** Ch2 says "Raspberry Pi-based hardware". Ch3 says "a MEMS microphone … a microphone preamplifier". | Ch2 (Theoretical Discussion), Ch3 | The device is an **ESP32**. The **build that was tested** used an electret microphone on a **MAX4466** preamplifier, Bluetooth Low Energy, MicroSD, a 20×4 LCD and a 10,000 mAh power bank, in a 3D-printed PLA casing. **Version 2.0** (INMP441 digital MEMS microphone with no preamplifier, Wi-Fi access point at 192.168.4.1) was *not* used in the evaluation; mention it only as the later revision. |
| 5 | **Wrong numbers in the Research Paradigm.** It says six lung sites, "thirty participants … and three patients", a paired t-test, McNemar's test "on the distribution of classification errors", a Mel-spectrogram, and cardiac classes "normal and murmur". | Ch2 | **Seven** lung sites (six fields + trachea) and five cardiac sites. **27 respondents** (13 patients, 13 general respondents, 1 health practitioner), plus three patients recorded at a private hospital. No paired t-test on the device. McNemar's test was used only for Hypothesis 1 (noise). The lung model fuses **MFCC + spectrogram + chromagram**. The heart models give **heart rate / S1–S2 timing** and **murmur present or absent**. See B3. |
| 6 | **The research questions don't match the plan.** Ch1 has 5 questions; the approved research plan and the IMRaD have **11**. Ch1's questions are lung-only ("respiratory") while the title says cardiopulmonary. | Ch1 | Use the plan's 11 questions (Section B1). The three hypotheses in Ch1 already match the plan word for word, so keep them. |
| 7 | **Sampling method conflict.** Ch3 says purposive sampling; the IMRaD says the 27 respondents were recruited by **convenience sampling**. | Ch3 | Use convenience sampling for the survey. If the class adviser says otherwise, change it in both papers. |
| 8 | **The acceptance questionnaire is described wrongly.** Ch1–3 say it measures "user-friendliness, usability, durability, functionality, perceived usefulness" and instructional support. | Ch1, Ch3 | The questionnaire was **adapted from UTAUT** (Venkatesh et al., 2003). It has four constructs: performance expectancy, effort expectancy, social influence, facilitating conditions. A fifth group of items asked about medical-device standards. **Durability was not measured.** The **instructional-support items were not in the questionnaire**, so RQ10 is unanswered; say so. |
| 9 | **Hedging about the heart work.** Ch3 says "If cardiac-sound classification is included in the final study…", and Ch2 says "If Ausculta includes cardiac classification…". | Ch2, Ch3 | It is included. Two heart models (a CNN + BiGRU heart-sound timing model and a 1-D CNN murmur detector) were trained and tested on **CirCor DigiScope**, and both run in the app. State this directly. |
| 10 | **Data split.** Ch3 says "where feasible, recordings from the same subject will be kept within a single partition". | Ch3 | This was **not** done for the original Edge Impulse model, so its scores are leaked and must not be quoted. It **was** done for the rebuilt models: a patient-wise split (65 / 30 / 31 patients), 5-fold cross-validation over all 126 ICBHI patients, and 189 CirCor test patients. Say both. |
| 11 | **Figure numbers clash.** Ch1 has Figure 1 (map). Ch2 has Figures 1–4, of which 1–3 are cybersecurity figures. Ch3 has Figures 3 and 4. | All | After deleting the cybersecurity figures, number figures and tables continuously (or per chapter, e.g. Figure 3.1, if your school format says so). |
| 12 | **The school header appears twice** at the top of every chapter. | All | Keep one. |
| 13 | **No reference list.** | All | Add one APA 7 reference list at the end. See B4 for what to add and remove. |
| 14 | **Never use these numbers:** 71.1%, 83.4% or 83.7% (leaked scores of the old model); 58.2%, 52.5% or 78.5% (the leaky rows of IMRaD Table 5); murmur "80%" (that was the target; the result was 66.7%). Never write "validated" or "diagnoses" about Resondi. | Ch4–5 | None of the chapters uses them now. Keep it that way when writing Ch4–5. |

### B1. Statement of the Problem: replace Ch1's five questions with the plan's eleven

> This study aimed to develop and evaluate Resondi: An IoT-Based AI-Assisted Auscultation Instrument for Cardiopulmonary Monitoring, Longitudinal Tracking, and Rehabilitation-Support System. Specifically, it sought to answer the following questions:
>
> 1. What is the quality of cardiopulmonary sound recordings captured using Resondi in terms of: signal quality; clarity; and noise level?
> 2. What are the specifications of the Resondi Smart Stethoscope in terms of: design; components; and cost?
> 3. What are the specifications of the Resondi Cardiopulmonary Monitoring Platform in terms of: user interface; system architecture; role-based access; and data management?
> 4. What are the specifications of the Resondi cardiopulmonary sound analysis system in terms of: audio preprocessing method; feature representations; CNN branch architecture; and feature-fusion architecture?
> 5. What is the response time of the Resondi system in terms of: smart-stethoscope connection; sound recording; recording-quality assessment; signal preprocessing; and classification output?
> 6. Is there a significant difference in the classification performance of the CNN-fusion model between clean and noise-contaminated cardiopulmonary sound recordings?
> 7. Is there a significant difference between the classification performance obtained from reference-dataset recordings and that obtained from Resondi device recordings?
> 8. Is there a significant difference between the recording quality of a conventional stethoscope and Resondi?
> 9. What is the level of acceptance of end users toward Resondi in terms of: user-friendliness; usability; durability; functionality; and perceived usefulness for community-based monitoring?
> 10. What are the preferences of end users regarding instructional support for Resondi in terms of: diagram-based auscultation-zone guidance; device manual clarity; overall ease of learning and self-use; and app navigation flow?
> 11. How can Resondi support longitudinal cardiopulmonary monitoring and practitioner-supervised rehabilitation through repeated sound recordings, comparison of monitoring records, AI-assisted summaries, and practitioner-approved recommendations?
>
> Questions 6, 7 and 8 are tested by the three null hypotheses below.

Under question 4, add balanced accuracy to the measures used anywhere that lists accuracy, precision, sensitivity, specificity and F1-score. Healthy breaths are about 53% of ICBHI, so plain accuracy rewards a model that always answers "Healthy".

### B2. Chapter 2 Theoretical Framework: replacement text

> **Theoretical Framework**
>
> This study rests on three bodies of theory, one for each thing it set out to measure: how a recording becomes a classification, whether a recording can be trusted and compared over time, and whether people will accept the system.
>
> **Digital signal processing and supervised machine learning with feature fusion.** A sound can be treated as a signal and transformed into features that describe its frequency content over time. In supervised learning, a model learns the relationship between such features and labels from annotated examples, and is then tested on data it did not learn from (Pramono et al., 2017; Rocha et al., 2019). Feature fusion extends this by giving the model several representations of the same sound at once. Tariq et al. (2022) combined mel-frequency cepstral coefficients (MFCCs), a spectrogram and a chromagram, each processed by its own convolutional branch, for lung and heart sound classification. Resondi's lung model follows that design. The theory also sets the condition for a fair test: an estimate is meaningful only if the test patients are independent of the training patients. This is why the rebuilt models were divided by patient and why the original model's scores, which were not, are not reported as evidence of performance.
>
> **Measurement reliability and longitudinal observation.** A comparison between two recordings is informative only if a difference between them reflects the patient and not the procedure. This is why the study fixes the recording sites and their order (seven lung sites, five cardiac sites) and assesses recording quality separately from classification (Tzeng et al., 2025). Longitudinal observation extends the same logic over time by pairing recordings of the same site across visits. In this study it shapes the design of the platform, but it was not itself evaluated, because no participant was recorded repeatedly.
>
> **Unified Theory of Acceptance and Use of Technology (UTAUT).** Venkatesh et al. (2003) propose that intention to use a technology depends on performance expectancy, effort expectancy, social influence and facilitating conditions. These four constructs organise the acceptance questionnaire and the end-user results. Acceptance measured this way describes readiness to use the prototype; it does not establish clinical effectiveness.

Delete Figures 1–3 (Amit; Cybermeter; NIST). If your format requires a figure here, draw a simple three-box figure: *Signal processing + feature fusion → classification*, *Fixed sites + quality check → comparable recordings*, *UTAUT → acceptance*.

### B3. Chapter 2 Research Paradigm: corrected Input–Process–Output text

> **Input.** The specifications of the Resondi device and platform (hardware components, cost of materials, user interface, role-based access and data management). The lung sound recordings: the ICBHI 2017 Respiratory Sound Database (126 adults, 6,898 breathing cycles), SPRSound (children), and recordings made on the Resondi device at seven standardized sites (six lung fields and the trachea). The heart sound recordings: the CirCor DigiScope Phonocardiogram Dataset, and device recordings at the four valve areas and Erb's point. Recording-quality indicators: signal strength, clarity ratings, and ambient noise in three settings. Response times of device connection, recording, quality assessment, preprocessing and classification. The ratings of 27 end-user respondents.
>
> **Process.** The design and development of the smart stethoscope (ESP32, acoustic chest piece, electret microphone with MAX4466 preamplifier, Bluetooth Low Energy, MicroSD, 20×4 LCD) and of the web-based monitoring platform with separate Lung and Heart modes. Audio preprocessing: resampling to 16 kHz, band-limiting, normalization and segmentation into 1-second windows. Feature extraction: MFCC, spectrogram and chromagram. Training of the three-branch CNN fusion model for the four lung-sound classes, and of the heart-sound timing and murmur models. The statistical treatment: mean, standard deviation, weighted mean and Cronbach's alpha; a 95 percent Wilson score interval and an exact binomial test against 25 percent chance; balanced accuracy with patient-level bootstrap confidence intervals; and McNemar's exact test for clean versus noise-contaminated recordings, all at the 0.05 level of significance.
>
> **Output.** A developed and documented Resondi smart stethoscope and monitoring platform with guided auscultation at seven lung and five cardiac sites. The measured recording quality and response times. The classification performance of the lung and heart models. The results of the three hypothesis tests. The level of end-user acceptance.

Redraw Figure 4 (the paradigm figure) to match the corrected text.

### B4. References

- **Remove** (they belong to other papers): Amit (2016), Cybermeter (2021), NIST (2014), Lincoln & Guba (1985), Birt et al. (2016), Souza et al. (2015), Oliveira et al. (2023, the BMI study), Zabransky et al. (2000), Chung (2015), Nendauni & Sadiki (2019), Sugiati (2019), Sukoco et al. (2022).
  - Keep Zulfiqar et al. (2021) only if Chapter 3 still cites it for adding noise.
- **Add** (from the IMRaD's reference list):
  - Tariq et al. (2022), the source of the fusion design;
  - Zhang et al. (2022), SPRSound;
  - Oliveira et al. (2022), CirCor, already cited in Ch2;
  - Venkatesh et al. (2003), UTAUT;
  - Kim et al. (2021);
  - Arts et al. (2020);
  - Baraeinejad et al. (2023);
  - Komaryshyn & Kogut (2026);
  - Rocha et al. (2019);
  - PSA (2025).
- **Missing authors:** Theme 5 cites "a 2022 study … in The Journal of Emergency Medicine" with no author. Add the authors from the article or remove the citation.
- **Too few sources, repeated many times.** Chapter 2 rests on about seven sources. Shehab et al. (2024) and Tzeng et al. (2025) are summarised again in almost every theme, often in the same words. A panel will read this as padding. See C2.

---

## C. Chapter by chapter

### C1. Chapter 1

| Part | Problem | Revision |
|---|---|---|
| Introduction ¶1 | "Resondition"; the old title | Fix the word; use the plan title. |
| Introduction ¶4 | No heart statistic, though the title says cardiopulmonary. "PCHRD (2023) … adult asthma prevalence of 8.7%" is not in either final paper. | Use the plan's figures: "Of 701,884 deaths registered in 2024, ischaemic heart disease led all causes at 19.1 percent (134,074 deaths), and pneumonia ranked fourth at 6.7 percent (47,260 deaths) (PSA, 2025)." Keep the 8.7% only if you can show the PCHRD source. |
| Introduction ¶4 | "Although the research plan demonstrates … it does not include specific local statistics…". This reads like a reviewer's comment pasted into the paper. | Delete the sentence and the one after it. |
| Introduction ¶5 | Says the system will be compared under clean and noise-contaminated conditions and against reference data, but never says what was found. | For a finished manuscript, end with one sentence on what the study did, not "will". |
| Statement of the Problem | 5 questions, lung-only, different title | Replace with B1. |
| Hypotheses | They match the plan. | Keep. Write "at the 0.05 level of significance". |
| Scope: Problem | "personal recordings captured through the device's recording feature"; "provide rehabilitation guidance and health exercises tailored to users' needs" | "recordings made with the Resondi device"; "suggests breathing and cardiac exercise plans that a practitioner must approve before the patient can start them". Add the delimitations from the IMRaD: lung classification is limited to four sound patterns and gives no diagnosis; the heart models were tested only on a public dataset, not on device recordings; every result goes to a practitioner. |
| Scope: Locale | "local hospitals, and home-based testing environments"; "PuertoPrincesa", "Highschool" | "a community area, a quiet room and a hospital ward in Puerto Princesa City, including a private hospital where three patients were recorded under an attending physician". Fix the spelling to "Puerto Princesa City National Science High School". Make sure the map really is on the next page. |
| Scope: Time Frame | late September to December | 20 July to 28 August 2026 for data collection (see B, row 3). |
| Scope: Participants | "individuals with lung and heart conditions, pulmonologists, cardiologists" | Give what happened. 27 survey respondents (13 patients, 13 general respondents, 1 health practitioner), all aged 18 or over (the IRB allowed no minors). Three hospital patients were recorded. Three physicians (a pulmonologist, a pediatric pulmonologist and a pediatrician) reviewed the reference labels, and two physicians rated the prototype. **No cardiologist has taken part yet**; the cardiologist's review of 25 CirCor recordings is still pending. |
| Significance | Fine. | Optional: add barangay health stations and rural health units, the intended users in both final papers. |

### C2. Chapter 2

| Part | Problem | Revision |
|---|---|---|
| Whole chapter | "Ausculta" 87 times | Whole-word replace with "Resondi". |
| Structure | The theme headings are inconsistent and out of order. The first theme has no number. "CNN-BASED DIGITAL AUSCULTATION…" appears twice, once as a free essay and once as "Theme 3". There is no Theme 1 or Theme 2 label. There are **two "Theme 5"s**, and the heart theme comes *after* the Synthesis. The step headings switch between "II – Cite the concept or theory", "## II. Cite the Concept or Theory" and "II. Cite Concept/Theory". | Number Themes 1–6 in order, with the heart murmur theme as Theme 6, **before** the Synthesis. Use one heading style throughout. If your teacher's format requires the Cite / Critique / Contrast / Stand / Cite further / Connect / Conclusion steps, keep them but word them the same way in every theme. |
| Repetition | Shehab (2024) and Tzeng (2025) are re-summarised in nearly every theme. The free essay after Theme 1 repeats Theme 1. | Merge the free essay and "CNN-Based Respiratory Sound Classification" into one theme. Cite Shehab and Tzeng fully once each and refer back after that. Use the freed space for the sources in B4, especially **Tariq et al. (2022)**, which is the actual basis of the fusion model and is never cited. |
| "The researcher" | Singular throughout | "The researchers". |
| Synthesis | "four major topic areas", all lung. Says the system "will classify recordings as good, acceptable, poor, or invalid". | Add the heart theme (CirCor, murmur detection) to the synthesis. Past tense. |
| Theoretical Discussion | "Raspberry Pi-based hardware"; "If hypothesis testing is included in the final methodology…" | ESP32. Delete the "if" sentence: the hypotheses were set and tested (H1 rejected; H2 and H3 could not be tested). |
| Theoretical Framework | Cybersecurity paper | Replace with B2. |
| Research Paradigm | Wrong numbers and methods | Replace with B3. |
| Definition of Terms | Mostly fine. "Wireless Data Transmission" and "IoT" overstate the link. | Add: *balanced accuracy, chromagram, CirCor DigiScope, data leakage, feature fusion, Heart Mode, ICBHI 2017, MFCC, murmur, patient-wise split, phonocardiogram, practitioner review, SPRSound, UTAUT*. For wireless transfer, say what exists: the tested build sent recordings by Bluetooth Low Energy or kept them on MicroSD; version 2.0 serves them over its own Wi-Fi to a phone, which uploads them. There is no automatic link from device to platform yet. |

### C3. Chapter 3

| Part | Problem | Revision |
|---|---|---|
| Opening paragraph | Promises "ethical considerations when dealing with … hazardous activities", but there is no safety section. | Either add a short "Risk and Safety" paragraph describing what you **actually** did (e.g. low-voltage battery device, cleaning the chest piece between participants), or delete "and hazardous activities". Don't describe a precaution you didn't take. |
| Research Design | Future tense, "Resondition", BLE timing listed as a measure | Past tense. "Developmental research design with quantitative evaluation." Response times were measured for device connection (4.55 s), recording, quality assessment, preprocessing and classification. |
| Participants | Says "the exact number … must be established before data collection and reported in the final manuscript" | Report it now. 27 respondents (13 patients, 13 general respondents, 1 health practitioner), recruited by convenience sampling, all 18 or over with written informed consent. Three patients were recorded at a private hospital under an attending physician who reviewed and consented to the procedure. Three physicians reviewed the reference labels. Note that the records do not show whether the three hospital patients are among the 27 survey responses. |
| Samples | The sentence "The dataset will be divided into training, validation" **is cut off**. Cardiac data is hedged. | "ICBHI 2017 (126 adult patients, 6,898 annotated breathing cycles, each labelled from its own crackle and wheeze flags as Healthy, Crackles, Wheezing, or Wheezing with Crackles) was divided **by patient** into training, validation and test sets of 65, 30 and 31 patients, balanced for labels and recording device, and was also evaluated by five-fold cross-validation over all 126 patients. SPRSound (children) was added to training; its 230 test children were held out. For heart sounds, the CirCor DigiScope dataset was divided by patient, with 189 test patients. The original Edge Impulse model's data were not divided by patient, so its scores are not reported as performance." |
| Instruments | "MEMS microphone … preamplifier"; the questionnaire description | Describe the tested build (B, row 4). Describe the questionnaire as UTAUT-adapted (B, row 8). For validity: two physicians rated the prototype on the instrument validation form (29 and 31 August 2026). For reliability: Cronbach's alpha was computed per construct (effort expectancy 0.76; performance expectancy 0.51; facilitating conditions 0.59). |
| Trustworthiness | From a qualitative study about body shaming | **Delete the whole section.** |
| Data Gathering diagram | Fine, but "Figure 3" clashes; "Longitudinal Monitoring and Practitioner Review Testing" reads as if it was tested | Renumber. Add a step "Running the rebuilt models on stored device recordings (45 recordings, 33 from the device)". State that the longitudinal and rehabilitation functions were built but not evaluated with users. |
| Conventional stethoscope comparison | Says recordings will be compared "to determine whether a significant difference exists" | Say what was recorded. Mean signal strength was about 45 dB (Resondi) against 32 dB (conventional), but the reference level, the stethoscope's make and model, and how its output was captured were not recorded. So these are indicative margins, not a signal-to-noise ratio, and no inferential test was possible. |
| **Data Analysis** | *Ardisia squamulosa* and an interview template | **Replace** with the text below. |
| Ethical Considerations | "will secure the necessary permission" | Report what happened. The school IRB (a registered nurse, an educator and the school administrator) approved the study as minimal risk on **16 July 2026**, with written consent from participants aged 18 or over and no minors. The SRC approved the plan on **17 July 2026**. Recordings were stored without direct identifiers under **RA 10173 (Data Privacy Act of 2012)**. This was school-level review, not a hospital ethics committee. |

**Data Analysis: replacement text**

> Descriptive statistics (mean, standard deviation, frequency and percentage) were used to summarize recording clarity, ambient noise, signal strength and response time. Acceptance ratings were summarized by weighted mean and standard deviation per UTAUT construct and interpreted against the five-point Likert scale; internal consistency was estimated with Cronbach's alpha.
>
> Agreement between the original model and the reference labels on the fifteen field recordings was reported as a proportion with a 95 percent Wilson score interval, and tested against the 25 percent expected by chance across four classes with an exact one-sided binomial test.
>
> The rebuilt lung models were judged primarily by balanced accuracy, the mean of the four per-class recalls, because healthy cycles make up about half of ICBHI. Plain accuracy, macro-averaged F1-score, per-class recall, Cohen's kappa and the confusion matrix were reported alongside it. Confidence intervals were 95 percent patient-level bootstrap intervals (1,000 resamples), and the fusion and MFCC networks were compared with a paired patient bootstrap of 5,000 resamples. The heart models were judged by S1 and S2 detection within 100 ms and heart-rate mean absolute error for the timing model, and by sensitivity (primary, with a pre-specified target of 80 percent), specificity, AUROC and Cohen's kappa for the murmur detector.
>
> Hypothesis 1 was tested by adding Gaussian noise at signal-to-noise ratios of 20, 10 and 5 dB to the same test cycles and comparing correct and incorrect classifications with McNemar's exact test, Holm-adjusted, at the 0.05 level. Hypotheses 2 and 3 were planned as tests of difference at the 0.05 level; Chapter 4 explains why they could not be carried out.
>
> Model training and bootstrap analyses were run in Python 3 (NumPy, SciPy, PyTorch); all other statistics were produced with jamovi 2.7 (R 4.6).

---

## D. Chapter 4: what to write (delete everything now in the file)

Use the IMRaD's Section IV and follow the order of the 11 research questions. Copy the tables and figures from the IMRaD; they are already checked. Key results for each question:

| RQ | Result to report | IMRaD source |
|---|---|---|
| 1 Recording quality | Signal about 45 dB (Resondi) vs 32 dB (conventional): 13 dB, about 4.5× the amplitude; indicative only. Clarity: 68% good, 25% acceptable, 7% poor (93% usable; the number of recordings rated was not recorded, so give percentages only). Ambient noise 24 / 35 / 42 dB (quiet room / ward / community). | Figs 9–10 |
| 2 Smart stethoscope | Describe the tested build and version 2.0. Bill of materials ₱2,775 (VER 2.0, PLA casing), fully loaded unit cost ₱4,000. Heart Mode: five sites. | Table 2, Figs 11–12 |
| 3 Platform | Web app in English and Filipino; Lung and Heart modes; history; same-site comparison; trend; roles for patient, practitioner and admin. Transfer today: the phone joins RESONDI_WIFI and uploads the recordings (no automatic gateway yet). | Figs 13–15 |
| 4 Analysis system | MFCC + spectrogram + chromagram, three CNN branches, fusion layer, four classes. Original model: 6 of 15 agreed = 40%, Wilson CI 19.8–64.3%, p = 0.148 (not a performance estimate). Rebuilt fusion: **40.0% balanced accuracy (CI 35.9–43.5)** over 126 patients by cross-validation, vs 34.0% for MFCC alone (+5.9 points, p = 0.008), and 56.3% on 230 children. Heart: S1 found 96.8%, S2 97.3%, heart-rate error **3.0 BPM**; murmur sensitivity **66.7%** (target 80%, not reached), specificity 97.1%, AUROC 0.96. **No result is on Resondi device recordings.** | Tables 3, 4, 6, 7 |
| 5 Response time | Connection 4.55 s, recording 15.00 s, quality check **144.68 s**, preprocessing 20.91 s, classification 3.97 s. The rebuilt fusion model: median 2.0 s per recording in the app. | Fig 21 |
| 6 H1 (noise) | **Rejected.** Balanced accuracy fell from 35.0% (clean) to 26.6 / 25.4 / 25.3% at 20 / 10 / 5 dB, i.e. chance. McNemar's exact test, Holm-adjusted p < .001 at every level. Note that this test used the MFCC network chosen on 11 Nov, not the fusion network. | RQ6 text |
| 7 H2 (dataset vs device) | **Not tested.** There are no device recordings with independent clinician labels, and the 15 field recordings aren't linked to their labels. Descriptively, on 33 device recordings the top score was only 27–34%, close to a uniform guess. | RQ7 text |
| 8 H3 (conventional vs Resondi) | **Not tested inferentially**, because the paired raw measurements weren't kept. Neither reject nor retain. | RQ8 text |
| 9 Acceptance | n = 27, overall **3.95 (Agree)**. Performance expectancy 4.09, effort expectancy 4.09, facilitating conditions 3.84, social influence 3.63. Alphas as in C3. Collected on the **earlier** version; durability not measured. | RQ9 text |
| 10 Instructional support | **Not answered.** The questionnaire had no such items. Nearest evidence: on access to training and support, 44% answered maybe, 30% yes, 26% no. | RQ10 text |
| 11 Longitudinal / rehab | **Built, not evaluated.** Same-site comparison, four-week trend, exercise plans that a practitioner must approve, and a session log all run in the app. No participant was recorded repeatedly, and no rehabilitation outcome was measured. | RQ11 text |

End Chapter 4 with the IMRaD's Discussion and its seven limitations.

---

## E. Chapter 5: what to write (delete all the template text)

**Summary.** One line per research question (the 11 in B1), then the salient findings. Section D already has the numbers.

**Conclusions** (adapted from the IMRaD):

> 1. Resondi acquires and organises lung recordings at seven standardized sites and heart recordings at five, works across the ambient conditions found in primary care, and produced a signal about 13 dB stronger than a conventional acoustic stethoscope.
> 2. The classification component is not yet demonstrated on the device. The original model's 40 percent agreement on fifteen recordings establishes neither that it works nor that it does not, and that model was trained on leaked data. Rebuilt with a patient-wise split, the three-branch fusion network reached 40.0 percent balanced accuracy on unseen patients against 25 percent chance, a significant gain over the single-branch design. Its accuracy on Resondi recordings has not been measured.
> 3. The heart-sound models time S1 and S2 and estimate heart rate closely on public data, but the murmur detector missed its 80 percent sensitivity target, and neither has been tested on device recordings.
> 4. Hypothesis 1 was rejected: added noise reduces the classifier to chance. Hypotheses 2 and 3 could not be tested on the data kept.
> 5. End users rated the earlier version favourably (3.95, Agree); the current version has not been surveyed.
> 6. The system does not replace clinical judgement. Every result goes to a practitioner, and on this evidence that is a requirement, not a precaution.

**Recommendations.** Use the IMRaD's nine recommendations, grouped by who acts on them:

- **Future researchers:**
  - score the fusion model on labelled device recordings;
  - build a Philippine lung-sound dataset on the device, with two blinded clinicians per breathing cycle;
  - measure the device's frequency response from 20 Hz;
  - test the heart models on cardiologist-labelled device recordings;
  - raise murmur sensitivity to 80 percent;
  - complete the cardiologist's review of the 25 CirCor recordings.
- **Developers:**
  - cut the 145-second quality check so it can run before every classification;
  - replace the PLA casing with a heat-tolerant material;
  - re-measure recording quality on version 2.0;
  - evaluate the nine-site protocol against the seven-site protocol.
- **Schools / DOST / DOH:** write these only as far as the findings support. For example: pilot the system under practitioner supervision, but not as a screening programme yet.

---

## F. Things only the team can supply

- Whether your adviser wants the plan's title and its 11 questions. That is the recommendation here, because the IMRaD answers exactly those 11.
- Whether Chapters 1–3 should be in past tense (finished manuscript) or kept as a proposal.
- The authors of the 2022 *Journal of Emergency Medicine* study (Ch2, Theme 5).
- The source for "adult asthma prevalence of 8.7%" (PCHRD, 2023), or drop it.
- Whether the three hospital patients are among the 27 survey respondents.
- What safety precautions were actually taken during recording, for the "hazardous activities" sentence.
