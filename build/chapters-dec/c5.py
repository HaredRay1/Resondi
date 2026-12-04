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
    "Hypothesis 1 was rejected: added noise at 20, 10, and 5 dB lowered balanced accuracy from 35.0 percent to 26.6, 25.4, and 25.3 "
    "percent (McNemar's exact test, Holm-adjusted p < .001 at every level).",
    "Hypothesis 2 could not be tested, because no device recordings have independent clinician-assigned labels.",
    "Hypothesis 3 could not be tested inferentially, because the paired raw measurements were not retained.",
    "Twenty-seven respondents rated the earlier version 3.95 overall (Agree): performance expectancy and effort expectancy 4.09, "
    "facilitating conditions 3.84, and social influence 3.63. Durability was not measured.",
    "Not answered: the questionnaire had no items on instructional support. Access to training and technical support was the least "
    "certain item (44 percent answered maybe).",
    "Same-site comparison, a four-week trend, practitioner-approved exercise plans, and session records were built and run in the "
    "application, but none was evaluated with users over time.",
]

CONCLUSIONS = [
    "Resondi acquires and organizes lung recordings at seven standardized sites and heart recordings at five, works across the "
    "ambient conditions found in primary care, and produced a signal about 13 dB stronger than a conventional acoustic stethoscope.",
    "The classification component is not yet demonstrated on the device. The original model's 40 percent agreement on fifteen "
    "recordings establishes neither that it works nor that it does not, and that model was trained on leaked data. Rebuilt with a "
    "patient-wise division, the three-branch fusion network reached 40.0 percent balanced accuracy on unseen patients against 25 "
    "percent chance, a significant gain over the single-branch design, but its accuracy on Resondi recordings has not been measured.",
    "The heart-sound models time S1 and S2 and estimate heart rate closely on public data, but the murmur detector missed its 80 "
    "percent sensitivity target, and neither model has been tested on device recordings.",
    "Hypothesis 1 was rejected: added noise reduces the classifier to chance. Hypotheses 2 and 3 could not be tested on the data kept.",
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
     "against the seven-site protocol on the same patients, and survey the current version, including its instructional support."),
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
