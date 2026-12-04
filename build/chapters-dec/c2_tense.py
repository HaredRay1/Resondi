"""Chapter 2: sentences that described the study as future or proposed, now in the past or present tense (user,
4 Dec 2026: "make the chapter 2 past tense if already done"). What the study did is past; what the system does is
present; what the literature says is left alone. Statements about the reference-versus-device comparison and the
durability rating say that these were not carried out, because they were not.

Old text is written with "Resondi"; the file still says "Ausculta" until save, so both are tried.
"""
from docx.oxml.ns import qn

WHY = "Tense: the study is finished (user, 4 Dec)."
NOT_DONE = "The comparison was planned but not carried out; the text now says so instead of promising it."

PAIRS = [
    ("the proposed Resondi system aims to address", "the Resondi system was developed to address", WHY),
    ("its proposed CNN fusion architecture will examine complementary acoustic features",
     "its CNN fusion architecture combines complementary acoustic features", WHY),
    ("as the proposed system incorporates", "as the system incorporates", WHY),
    ("including the proposed Resondi prototype", "including the Resondi prototype", WHY),
    ("Resondi is intended to integrate several stages", "Resondi integrates several stages", WHY),
    ("Its planned workflow includes", "Its workflow includes", WHY),
    ("the proposed direction of Resondi", "the direction taken by Resondi", WHY),
    ("Their work is relevant to the proposed CNN fusion architecture, although the performance of Resondi’s particular "
     "architecture must be established through its own experiments.",
     "Their work is relevant to Resondi's CNN fusion architecture, although the performance of that particular "
     "architecture had to be established through its own experiments.", WHY),
    ("a practical gap for the proposed study: the performance of these methods must still be examined",
     "a practical gap for this study: the performance of these methods had to be examined", WHY),
    ("The reviewed literature will guide the development", "The reviewed literature guided the development", WHY),
    ("The proposed prototype will use an ESP32-based device to acquire respiratory sounds",
     "The prototype uses an ESP32-based device to acquire lung and heart sounds", WHY),
    ("The respiratory sound classification component will use", "The respiratory sound classification component uses", WHY),
    ("These categories may include healthy or normal sounds", "These categories are healthy or normal sounds", WHY),
    ("will serve as the primary reference dataset for respiratory model development and evaluation.",
     "served as the primary reference dataset for respiratory model development and evaluation.", WHY),
    ("relevant to the proposed methodology", "relevant to the methodology", WHY),
    ("The study will evaluate classification performance using appropriate measures, including accuracy,",
     "The study evaluated classification performance using appropriate measures, including balanced accuracy, accuracy,", WHY),
    ("Recording quality will also be assessed", "Recording quality was also assessed", WHY),
    ("Testing under controlled noise conditions will help determine", "Testing under controlled noise conditions was used to determine", WHY),
    ("An additional evaluation will compare the model’s performance on reference-dataset recordings and recordings "
     "acquired through the Resondi prototype.",
     "A comparison of the model's performance on reference-dataset recordings and on recordings made with the Resondi "
     "prototype was also planned; it could not be carried out, because no device recordings had clinician-assigned labels.",
     NOT_DONE),
    ("The study will document these differences rather than assume that results obtained from the reference dataset "
     "automatically represent the performance of the prototype.",
     "The study therefore does not assume that results obtained from the reference dataset represent the performance of "
     "the prototype.", NOT_DONE),
    ("the study aims to determine the technical feasibility and usability of the proposed system",
     "the study aimed to determine the technical feasibility and usability of the system", WHY),
    ("because the proposed CNN fusion architecture will examine acoustic features",
     "because its CNN fusion architecture examines acoustic features", WHY),
    ("Therefore, Resondi will incorporate recording-quality assessment and evaluate how",
     "Therefore, Resondi incorporates recording-quality assessment, and the study evaluated how", WHY),
    ("For this reason, Resondi will use the ICBHI 2017 Respiratory Sound Database as its primary reference dataset and "
     "separately evaluate recordings acquired through the prototype, where feasible.",
     "For this reason, the study used the ICBHI 2017 Respiratory Sound Database as its primary reference dataset and "
     "evaluated recordings made with the prototype separately.", WHY),
    ("This approach will help determine whether the model performs consistently across the different recording sources.",
     "Without clinician labels on the device recordings, however, it could not yet determine whether the model performs "
     "consistently across the different recording sources.", NOT_DONE),
    ("The proposed system will integrate", "The system integrates", WHY),
    ("The respiratory classification model will use", "The respiratory classification model uses", WHY),
    ("The platform will also organize", "The platform also organizes", WHY),
    ("Its technical performance will be evaluated through classification metrics and recording-quality tests, while its "
     "usability will be assessed in terms of user-friendliness, usability, durability, functionality, and perceived usefulness.",
     "Its technical performance was evaluated through classification metrics and recording-quality tests, and its "
     "acceptance through an end-user survey.", "Tense; durability was not rated, so it is no longer promised."),
    ("Resondi aims to address selected", "Resondi addresses selected", WHY),
    ("The proposed system will use audio preprocessing", "The system uses audio preprocessing", WHY),
    ("because the proposed device may use different recording hardware", "because the device uses different recording hardware", WHY),
    ("Therefore, the researchers must evaluate the model", "Therefore, the researchers evaluated the model", WHY),
    ("This will help determine whether the proposed approach can classify", "This evaluation was meant to determine whether the approach can classify", WHY),
    ("the proposed CNN fusion approach", "the CNN fusion approach", WHY),
    ("because the proposed system will use a CNN fusion architecture", "because the system uses a CNN fusion architecture", WHY),
    ("because the proposed device may use different hardware", "because the device uses different hardware", WHY),
    ("In comparison, Resondi proposes a broader workflow", "In comparison, Resondi has a broader workflow", WHY),
    ("Resondi aims to integrate these functions", "Resondi integrates these functions", WHY),
    ("the proposed platform will also organize", "the platform also organizes", WHY),
    ("although the performance of the proposed model must be established independently",
     "although the performance of Resondi's model had to be established independently", WHY),
    ("when implemented in the proposed device", "when implemented in the device", WHY),
    ("The concepts discussed in the literature will guide", "The concepts discussed in the literature guided", WHY),
    ("The proposed system will use an ESP32-based device to acquire respiratory sounds",
     "The system uses an ESP32-based device to acquire lung and heart sounds", WHY),
    ("The study will further compare model performance on reference-dataset recordings and recordings acquired through "
     "the Resondi prototype.",
     "A comparison of model performance on reference-dataset recordings and Resondi recordings was planned but could not "
     "be made, because no device recordings had clinician-assigned labels.", NOT_DONE),
    ("This comparison will help identify whether differences in recording equipment or environmental conditions affect "
     "classification results.",
     "Whether differences in recording equipment or environmental conditions affect classification therefore remains to "
     "be measured.", NOT_DONE),
    ("the platform will organize repeated recordings", "the platform organizes repeated recordings", WHY),
    ("A practitioner-review workflow will allow", "A practitioner-review workflow allows", WHY),
    ("will be maintained as separate information", "are maintained as separate information", WHY),
    ("The prototype will also undergo user evaluation in terms of user-friendliness, usability, durability, "
     "functionality, and perceived usefulness.",
     "The prototype also underwent an end-user acceptance evaluation.", "Tense; durability was not rated."),
    ("These measures will help assess", "These measures assessed", WHY),
    ("the study aims to investigate the technical feasibility", "the study investigated the technical feasibility", WHY),
    ("The system will support the organization", "The system supports the organization", WHY),
    ("which aims to combine respiratory sound recording", "which combines respiratory sound recording", WHY),
    ("the proposed system is intended to allow", "the system allows", WHY),
    ("part of the proposed workflow", "part of the workflow", WHY),
    ("The proposed device will acquire respiratory sounds through its stethoscope-based recording hardware and transfer",
     "The device acquires respiratory sounds through its stethoscope-based recording hardware and transfers", WHY),
    ("the system is intended to assess its quality", "the system assesses its quality", WHY),
    ("The AI model will classify", "The AI model classifies", WHY),
    ("will serve as a primary dataset", "served as a primary dataset", WHY),
    ("To reduce the risk of overly optimistic results, training and testing data should be separated appropriately, with "
     "data partitioning designed to prevent recordings from the same individual from leaking across the training and "
     "testing sets.",
     "To reduce the risk of overly optimistic results, the rebuilt models divided the data by patient, so that recordings "
     "from the same individual did not appear in both the training and testing sets.", WHY),
    ("The researchers will then evaluate", "The researchers then evaluated", WHY),
    ("the mobile application will organize", "the mobile application organizes", WHY),
    ("Practitioner review will be incorporated as", "Practitioner review is incorporated as", WHY),
    ("Any longitudinal changes will be presented as", "Any longitudinal changes are presented as", WHY),
    ("Finally, usability evaluation may examine user-friendliness, usability, functionality, durability, and perceived usefulness.",
     "Finally, end-user acceptance was evaluated with a questionnaire.", "Tense; durability was not rated."),
    ("Resondi aims to address not only", "Resondi addresses not only", WHY),
    ("are proposed as complementary components", "are complementary components", WHY),
    ("which aims to support respiratory sound recording", "which supports respiratory sound recording", WHY),
    ("Resondi proposes to organize respiratory recordings", "Resondi organizes respiratory recordings", WHY),
    ("This approach is intended to support comparison", "This approach supports comparison", WHY),
    ("The proposed device will acquire respiratory sounds through its digital stethoscope hardware and organize",
     "The device acquires respiratory sounds through its digital stethoscope hardware and organizes", WHY),
    ("The proposed respiratory sound categories include normal sounds, wheezes, crackles, and the combination of wheezes "
     "and crackles, depending on the categories supported by the selected dataset and trained model.",
     "The respiratory sound categories are normal sounds, wheezes, crackles, and the combination of wheezes and crackles.", WHY),
    ("the system is intended to assess recording quality and flag", "the system assesses recording quality and flags", WHY),
    ("The application will allow authorized users", "The application allows authorized users", WHY),
    ("the researchers plan to use the ICBHI 2017 Respiratory Sound Database and assess",
     "the researchers used the ICBHI 2017 Respiratory Sound Database and SPRSound and assessed", WHY),
    ("These metrics will evaluate the model’s classification performance, while the longitudinal monitoring function "
     "will require separate testing to determine whether recordings can be consistently organized and compared over time.",
     "These metrics evaluated the model's classification performance; the longitudinal monitoring function requires "
     "separate testing, which was not carried out because no participant was recorded repeatedly.", WHY),
    ("Practitioner review will remain important", "Practitioner review remains important", WHY),
    ("Any displayed changes will represent", "Any displayed changes represent", WHY),
    ("Resondi aims to support organized", "Resondi supports organized", WHY),
    ("are proposed features intended to support this process", "are features intended to support this process", WHY),
    ("technical performance of the proposed device", "technical performance of the device", WHY),
    ("because the proposed device may combine heart sound recording with an algorithm that analyzes the acquired audio",
     "because the device combines heart sound recording with models that analyze the acquired audio", WHY),
    ("The proposed system may investigate whether combining spectrogram, MFCC, and chroma-based representations can "
     "support the classification",
     "Resondi's lung model investigated whether combining spectrogram, MFCC, and chroma-based representations supports "
     "the classification", WHY),
    ("These findings support Resondi’s proposed recording quality control process, which will classify recordings",
     "These findings support Resondi's recording quality control process, which classifies recordings", WHY),
    ("The proposed CNN fusion model will then be evaluated using appropriate classification metrics and a carefully "
     "separated testing dataset.",
     "The CNN fusion model was then evaluated using appropriate classification metrics on patients held out from training.", WHY),
    ("Data partitioning should also prevent recordings from the same individual from appearing in both training and "
     "testing sets when this is relevant to the dataset structure.",
     "The data were divided by patient, so recordings from the same individual did not appear in both training and "
     "testing sets.", WHY),
    ("This approach is intended to reduce the risk", "This approach reduces the risk", WHY),
    ("practitioner-assisted assessment is proposed as a separate stage", "practitioner-assisted assessment is a separate stage", WHY),
    ("The proposed system is not intended", "The system is not intended", WHY),
    ("Resondi proposes to address this need", "Resondi addresses this need", WHY),
    ("The system will allow authorized users", "The system allows authorized users", WHY),
    ("The longitudinal function will need to be evaluated separately from the classification model to determine whether "
     "recordings can be consistently organized and compared.",
     "The longitudinal function needs to be evaluated separately from the classification model; this was not done in "
     "the present study.", WHY),
    ("the proposed system’s components", "the system's components", WHY),
    ("Resondi’s proposed combination", "Resondi's combination", WHY),
    ("These gaps justify the development and evaluation of the proposed prototype.",
     "These gaps justified the development and evaluation of the prototype.", WHY),
    ("the feasibility of the proposed system", "the feasibility of the system", WHY),
]

WHYC = "Citation checked against the publication (4 Dec 2026)."
PAIRS += [
    ("Similarly, Perna and Tagarelli (2023) reviewed 62 studies", "Similarly, Garcia-Mendez et al. (2023) reviewed 62 studies",
     "The review of 62 studies is by Garcia-Mendez et al. (2023), Bioengineering; Perna and Tagarelli have no 2023 paper on this."),
    ("(Perna & Tagarelli, 2023; Tzeng et al., 2025)", "(Garcia-Mendez et al., 2023; Tzeng et al., 2025)", WHYC),
    ("is demonstrated by a 2022 study titled Continuous Monitoring Versus Intermittent Auscultation of Wheezes in Patients "
     "Presenting With Acute Respiratory Distress, published in The Journal of Emergency Medicine.",
     "is demonstrated by Au et al. (2022) in their study Continuous Monitoring Versus Intermittent Auscultation of Wheezes in "
     "Patients Presenting With Acute Respiratory Distress, published in The Journal of Emergency Medicine.",
     "The study's authors were missing; found and added."),
    ("associated with the George B. Moody PhysioNet Challenge 2022, provide",
     "associated with the George B. Moody PhysioNet Challenge 2022 (Reyna et al., 2023), provide", WHYC),
    ("Another relevant resource is the George B. Moody PhysioNet Challenge 2022, which",
     "Another relevant resource is the George B. Moody PhysioNet Challenge 2022 (Reyna et al., 2023), which", WHYC),
]


def apply(c):
    c.sec("Tense (whole chapter)")
    missing = []
    for old, new, why in PAIRS:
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
                if not done:   # spans runs: rewrite the paragraph's text into its main run
                    c._set_text(p, p.text.replace(variant, new))
                c.log.append((c.section, "Revised", variant, new, why))
            if hit:
                break
        if not hit:
            missing.append(old[:70])
    assert not missing, ("tense pairs not found", missing)
