"""Chapter 5 (Drive file RESONDI - C5.docx, edited 25 Nov 2026).

The file held only the template (guidelines, coconut-husk, mushroom and Lumbuy-lumbuyan examples, empty Problem
lines). Its headings and their format are kept; the content is written from the IMRaD's results, conclusion and
recommendations.
"""
from c1 import RQS
from engine2 import TITLE

FINDINGS = [
    "Resondi produced a mean signal strength of about 45 dB against 32 dB for a conventional stethoscope, a 13 dB margin or about "
    "4.5 times the amplitude, measured without a common reference. Ninety-three percent of recordings were rated good (68 percent) "
    "or acceptable (25 percent), and recordings were made at ambient noise levels of 24, 35, and 42 dB.",
    "The evaluated field build combined an ESP32, an electret microphone on a MAX4466 preamplifier, Bluetooth Low Energy, MicroSD "
    "storage, a 20 × 4 LCD, and a 10,000 mAh power bank in a PLA casing; version 2.0 replaces the microphone with an INMP441 and "
    "Bluetooth with a Wi-Fi access point. One version 2.0 unit costs ₱2,775 in materials and ₱4,000 fully loaded.",
    "The platform is a bilingual web application with Lung and Heart modes, separate patient, practitioner, and administrator "
    "roles, recordings filed by site and date, same-site comparison, and trend charts. Recordings reach it through a phone that "
    "downloads them from the device; an automatic gateway is not yet built.",
    "The lung analysis system fuses MFCCs, a spectrogram, and a chromagram in three CNN branches. The original model agreed with "
    "reference labels on 6 of 15 recordings (40 percent, 95 percent CI 19.8 to 64.3, p = 0.148). Rebuilt with a patient-wise "
    "division, the fusion network reached 40.0 percent balanced accuracy on unseen ICBHI patients, 5.9 points above the "
    "single-branch network (p = 0.008), and 56.3 percent on held-out children. The heart models estimated heart rate with a mean "
    "error of 3.0 beats per minute and detected murmurs with 66.7 percent sensitivity and 97.1 percent specificity on CirCor test "
    "patients. No model has been scored on labelled Resondi device recordings.",
    "Device connection took 4.55 seconds, recording 15.00 seconds, recording-quality assessment 144.68 seconds, preprocessing 20.91 "
    "seconds, and classification 3.97 seconds; the rebuilt fusion network took a median of 2.0 seconds per recording in the application.",
    "The null hypothesis was rejected: added noise at 20, 10, and 5 dB lowered balanced accuracy from 35.0 percent to 26.6, 25.4, and 25.3 "
    "percent (McNemar's exact test, Holm-adjusted p < .001 at every level).",
    "Twenty-seven respondents rated the earlier version 3.95 overall (Agree): performance expectancy and effort expectancy 4.09, "
    "facilitating conditions 3.84, and social influence 3.63. Durability was not measured.",
    "Same-site comparison, a four-week trend, practitioner-approved exercise plans, and session records were built and run in the "
    "application, but none was evaluated with users over time.",
]

CONCLUSIONS = [
    "Resondi acquires and organizes lung recordings at seven standardized sites and heart recordings at five, works across the "
    "ambient conditions found in primary care, and produced a signal about 13 dB stronger than a conventional acoustic stethoscope.",
    "The device can be built for ₱2,775 in materials, and the platform files every recording by site with separate "
    "patient, practitioner, and administrator roles; the 145-second recording-quality check is the main limit on "
    "response time, and the longitudinal and rehabilitation functions are built but not yet evaluated with users.",
    "The classification component is not yet demonstrated on the device. The original model's 40 percent agreement on fifteen "
    "recordings establishes neither that it works nor that it does not, and that model was trained on leaked data. Rebuilt with a "
    "patient-wise division, the three-branch fusion network reached 40.0 percent balanced accuracy on unseen patients against 25 "
    "percent chance, a significant gain over the single-branch design, but its accuracy on Resondi recordings has not been measured.",
    "The heart-sound models time S1 and S2 and estimate heart rate closely on public data, but the murmur detector missed its 80 "
    "percent sensitivity target, and neither model has been tested on device recordings.",
    "The null hypothesis was rejected: added noise reduces the classifier to chance, so recordings must be checked for noise "
    "before they are classified.",
    "End users rated the earlier version favourably (3.95, Agree); the current version has not been surveyed.",
    "The system does not replace clinical judgement. Every result goes to a practitioner, and on this evidence that arrangement is a "
    "requirement, not a precaution.",
]

RECS = [
    ("Future Researchers.",
     "Score the fusion network against reference labels on recordings from the Resondi device, beginning with the fifteen field "
     "recordings if their labels can be recovered, and report balanced accuracy, per-class recall, and Cohen's kappa with confidence "
     "intervals. Collect and clinically label a Philippine lung sound dataset on the device, with two independent, blinded clinicians "
     "per breathing cycle, ethics approval, and consent. Complete the cardiologist's blinded review of the 25 CirCor recordings, raise "
     "the murmur detector's sensitivity to its 80 percent target on new patients, measure the device's frequency response from 20 Hz, "
     "and test the heart models on Resondi heart recordings labelled by a cardiologist."),
    ("Developers of Resondi.",
     "Reduce the 145-second automated quality check so that it can run before every classification. Replace the 3D-printed PLA "
     "enclosure, which softens at temperatures reachable inside a vehicle in tropical conditions, with a material suitable for field "
     "use, and repeat the signal-strength and clarity measurements on the version 2.0 build. Evaluate the planned nine-site protocol "
     "against the seven-site protocol on the same patients, and survey the current version."),
    ("Health Institutions, the Department of Health (DOH), and the Department of Science and Technology (DOST).",
     "Use Resondi only under practitioner supervision, as a recording and review aid, and not yet as a screening programme, until "
     "its classifier has been scored on labelled device recordings from Filipino patients. Support the collection of a "
     "clinician-labelled Philippine heart and lung sound dataset, which no public dataset provides."),
]


def apply(c):
    m_head = c.find("Summary")
    m_item = c.find("Problem 1.")
    m_intro = c.find("Based on the findings of the study")

    c.sec("Summary")
    c.delete_after(m_head, "The rest of the chapter was the template: guidelines, empty “Problem 1/2/3” lines, and examples from "
                           "other studies (coconut husk, mushroom substrate, Lumbuy-lumbuyan leaf extract).")
    a = c.new_para(m_head._p, m_intro, [(f"This study developed and evaluated {TITLE}. It sought to answer the following "
                                         "questions:", False)], "Summary of the study.")._p
    for i, q in enumerate(RQS, 1):
        a = c.new_para(a, m_item, [(f"Problem {i}. ", True), (q, False)], "Research question, as in Chapter 1.")._p

    c.sec("Salient Findings")
    a = c.new_para(a, m_intro, [("", False)], None, log=False)._p
    a = c.new_para(a, m_head, [("Salient Findings", True)], "Heading kept from the template.")._p
    for i, f in enumerate(FINDINGS, 1):
        a = c.new_para(a, m_item, [(f"Problem {i}. ", True), (f, False)], "From Chapter 4.")._p

    c.sec("Conclusions")
    a = c.new_para(a, m_intro, [("", False)], None, log=False)._p
    a = c.new_para(a, m_head, [("Conclusions", True)], "Heading kept from the template.")._p
    a = c.new_para(a, m_intro, [("Based on the findings of the study, the following conclusions were drawn:", False)], "")._p
    for i, t in enumerate(CONCLUSIONS, 1):
        a = c.new_para(a, m_item, [(f"{i}. ", True), (t, False)], "Adapted from the IMRaD's conclusion.")._p

    c.sec("Recommendations")
    a = c.new_para(a, m_intro, [("", False)], None, log=False)._p
    a = c.new_para(a, m_head, [("Recommendations", True)], "Heading kept from the template.")._p
    a = c.new_para(a, m_intro, [("Based on the findings of the study, the following are hereby recommended:", False)], "")._p
    for lead, t in RECS:
        a = c.new_para(a, m_item, [(lead + " ", True), (t, False)], "From the IMRaD's recommendations, grouped by who acts.")._p


# References (user, 4 Dec 2026: "confirm the facts"): every entry below was checked against the publisher, Crossref,
# PubMed Central or the issuing body on 4 Dec 2026. *...* marks italics (APA 7).
REFERENCES = [
    "Au, Y. K., Muqeem, T., Fauveau, V. J., Cardenas, J. A., Geris, B. S., Hassen, G. W., & Glass, M. (2022). Continuous monitoring versus intermittent auscultation of wheezes in patients presenting with acute respiratory distress. *The Journal of Emergency Medicine, 63*(4), 582–591. https://doi.org/10.1016/j.jemermed.2022.07.001",
    "Chen, J., Guo, Z., Xu, X., Jeon, G., & Camacho, D. (2024). Artificial intelligence for heart sound classification: A review. *Expert Systems, 41*(4), Article e13535. https://doi.org/10.1111/exsy.13535",
    "Escudero-Mancebo, D., Fernández-Villalobos, N., Martín-Llorente, Ó., & Martínez-Monés, A. (2023). Research methods in engineering design: A synthesis of recent studies using a systematic literature review. *Research in Engineering Design, 34*(2), 221–256. https://doi.org/10.1007/s00163-022-00406-y",
    "Garcia-Mendez, J. P., Lal, A., Herasevich, S., Tekin, A., Pinevich, Y., Lipatov, K., Wang, H.-Y., Qamar, S., Ayala, I. N., Khapov, I., Gerberi, D. J., Diedrich, D., Pickering, B. W., & Herasevich, V. (2023). Machine learning for automated classification of abnormal lung sounds obtained from public databases: A systematic review. *Bioengineering, 10*(10), Article 1155. https://doi.org/10.3390/bioengineering10101155",
    "Global Initiative for Asthma. (2023). *Global strategy for asthma management and prevention* (2023 update). https://ginasthma.org/2023-gina-main-report/",
    "Huang, D.-M., Huang, J., Qiao, K., Zhong, N.-S., Lu, H.-Z., & Wang, W.-J. (2023). Deep learning-based lung sound analysis for intelligent stethoscope. *Military Medical Research, 10*(1), Article 44. https://doi.org/10.1186/s40779-023-00479-3",
    "Leng, S., Tan, R. S., Chai, K. T. C., Wang, C., Ghista, D., & Zhong, L. (2015). The electronic stethoscope. *BioMedical Engineering OnLine, 14*, Article 66. https://doi.org/10.1186/s12938-015-0056-y",
    "Oliveira, J., Renna, F., Costa, P. D., Nogueira, M., Oliveira, C., Ferreira, C., Jorge, A., Mattos, S., Hatem, T., Tavares, T., Elola, A., Rad, A. B., Sameni, R., Clifford, G. D., & Coimbra, M. T. (2022). The CirCor DigiScope dataset: From murmur detection to murmur classification. *IEEE Journal of Biomedical and Health Informatics, 26*(6), 2524–2535. https://doi.org/10.1109/JBHI.2021.3137048",
    "Philippine Statistics Authority. (2026). *Registered deaths in the Philippines, 2024* [Statistical release]. https://psa.gov.ph/statistics/vital-statistics",
    "Pramono, R. X. A., Bowyer, S., & Rodriguez-Villegas, E. (2017). Automatic adventitious respiratory sound analysis: A systematic review. *PLoS ONE, 12*(5), Article e0177926. https://doi.org/10.1371/journal.pone.0177926",
    "Reyna, M. A., Kiarashi, Y., Elola, A., Oliveira, J., Renna, F., Gu, A., Perez Alday, E. A., Sadr, N., Sharma, A., Kpodonu, J., Mattos, S., Coimbra, M. T., Sameni, R., Bahrami Rad, A., & Clifford, G. D. (2023). Heart murmur detection from phonocardiogram recordings: The George B. Moody PhysioNet Challenge 2022. *PLOS Digital Health, 2*(9), Article e0000324. https://doi.org/10.1371/journal.pdig.0000324",
    "Rocha, B. M., Filos, D., Mendes, L., Serbes, G., Ulukaya, S., Kahya, Y. P., Jakovljevic, N., Turukalo, T. L., Vogiatzis, I. M., Perantoni, E., Kaimakamis, E., Natsiavas, P., Oliveira, A., Jácome, C., Marques, A., Maglaveras, N., Paiva, R. P., Chouvarda, I., & de Carvalho, P. (2019). An open access database for the evaluation of respiratory sound classification algorithms. *Physiological Measurement, 40*(3), Article 035001. https://doi.org/10.1088/1361-6579/ab03ea",
    "Shehab, S. A., Mohammed, K. K., Darwish, A., & Hassanien, A. E. (2024). Deep learning and feature fusion-based lung sound recognition model to diagnoses the respiratory diseases. *Soft Computing, 28*(19), 11667–11683. https://doi.org/10.1007/s00500-024-09866-x",
    "Tariq, Z., Shah, S. K., & Lee, Y. (2022). Feature-based fusion using CNN for lung and heart sound classification. *Sensors, 22*(4), Article 1521. https://doi.org/10.3390/s22041521",
    "Tzeng, J.-T., Li, J.-L., Chen, H.-Y., Huang, C.-H., Chen, C.-H., Fan, C.-Y., Huang, E. P.-C., & Lee, C.-C. (2025). Improving the robustness and clinical applicability of automatic respiratory sound classification using deep learning–based audio enhancement: Algorithm development and validation. *JMIR AI, 4*, Article e67239. https://doi.org/10.2196/67239",
    "Venkatesh, V., Morris, M. G., Davis, G. B., & Davis, F. D. (2003). User acceptance of information technology: Toward a unified view. *MIS Quarterly, 27*(3), 425–478. https://doi.org/10.2307/30036540",
    "Wang, Z., & Sun, Z. (2024). Performance evaluation of lung sounds classification using deep learning under variable parameters. *EURASIP Journal on Advances in Signal Processing, 2024*(1), Article 51. https://doi.org/10.1186/s13634-024-01148-w",
    "World Health Organization. (2023, January 30). *Rehabilitation* [Fact sheet]. https://www.who.int/news-room/fact-sheets/detail/rehabilitation",
    "Zhang, Q., Zhang, J., Yuan, J., Huang, H., Zhang, Y., Zhang, B., Lv, G., Lin, S., Wang, N., Liu, X., Tang, M., Wang, Y., Ma, H., Liu, L., Yuan, S., Zhou, H., Zhao, J., Li, Y., Yin, Y., . . . Lian, Y. (2022). SPRSound: Open-source SJTU paediatric respiratory sound database. *IEEE Transactions on Biomedical Circuits and Systems, 16*(5), 867–881. https://doi.org/10.1109/TBCAS.2022.3204910",
    "Zulfiqar, R., Majeed, F., Irfan, R., Rauf, H. T., Benkhelifa, E., & Belkacem, A. N. (2021). Abnormal respiratory sounds classification using deep CNN through artificial noise addition. *Frontiers in Medicine, 8*, Article 714811. https://doi.org/10.3389/fmed.2021.714811",
]


def add_references(c):
    import re
    from docx.shared import Inches
    from docx.text.paragraph import Paragraph
    c.sec("References")
    paras = c.paras()
    last = [p for p in paras if p.text.strip()][-1]
    m_head = c.find("Recommendations")
    m_item = c.find("Future Researchers.")
    a = c.new_para(last._p, m_item, [("", False)], None, log=False)._p
    a = c.new_para(a, m_head, [("References", True)], "The manuscript had no reference list; added from the "
                                                       "sources cited in Chapters 1–3, each checked on 4 Dec 2026.")._p
    for ref in sorted(REFERENCES):
        segs = [(part, False, i % 2 == 1) for i, part in enumerate(re.split(r"\*", ref)) if part]
        p = c.new_para(a, m_item, segs, "Checked against the publication.")
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        a = p._p
