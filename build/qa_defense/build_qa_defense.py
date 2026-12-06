"""Research-defense Q&A guide for the final papers (6 Dec 2026).

Every number is taken from the final papers in `Final Papers/` (Chapters 1-5, IMRaD). If a paper changes,
change the matching answer here and rebuild. For the team only; it is not part of the submission.

    python build/qa_defense/build_qa_defense.py            -> papers-support/Resondi-Defense-QA-Guide.docx
    (PDF: wpspdf.ps1 <docx> <pdf>)
"""
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "papers-support", "Resondi-Defense-QA-Guide.docx")
GREY = RGBColor(0x55, 0x55, 0x55)

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(1)
    s.top_margin = s.bottom_margin = Inches(0.9)
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(4)


def para(text="", size=11, bold=False, italic=False, color=None, align=None, after=4, before=0, indent=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold, r.italic = bold, italic
    if color is not None:
        r.font.color.rgb = color
    return p


def head(text):
    p = para(text, size=13, bold=True, before=10, after=4)
    p.paragraph_format.keep_with_next = True


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def table(header, rows, widths, size=10):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(size)
        shade(c, "E7E6E6")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(v)
            r.font.size = Pt(size)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


N = [0]


def qa(q, a, push=None):
    N[0] += 1
    p = para(f"{N[0]}. {q}", bold=True, before=6, after=2)
    p.paragraph_format.keep_with_next = True
    para(a, indent=0.25, after=2)
    if push:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run("If pushed: ")
        r.bold, r.italic = True, True
        r2 = p.add_run(push)
        r2.italic = True


# ------------------------------------------------------------------ cover
para("RESONDI", size=20, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
para("Research Defense Q&A Guide", size=15, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
para("For the team, to prepare for the defense of the final papers (Chapters 1–5, IMRaD and research plan). "
     "Not part of the submission. Every number below comes from the final papers of 5 December 2026.",
     size=10, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

head("How to answer")
for line in [
    "Lead with the number, then say what limits it. Example: \"40 percent balanced accuracy on patients the model "
    "never heard, against 25 percent by chance. It has not yet been scored on recordings from our own device.\"",
    "Keep answers to two or three sentences. Stop talking once the question is answered.",
    "Give the limitation before the panel finds it. The papers state every weakness openly; a panel respects that "
    "more than a better-looking number.",
    "If you do not know, say so: \"That was not recorded in our data.\" Never guess a figure.",
    "Point to the page: \"It's in Chapter 4, Table 2\" or \"IMRaD Table 5.\"",
]:
    para("•  " + line, indent=0.1, after=3)

# ------------------------------------------------------------------ numbers
head("A. Numbers to know cold")
table(["What", "Figure", "Where"], [
    ["Sites", "7 lung (trachea + 6 lung fields); 5 heart (aortic, pulmonic, tricuspid, mitral, Erb's point)", "Ch. 4, P2"],
    ["Signal", "~45 dB vs ~32 dB conventional = 13 dB ≈ 4.5× amplitude (indicative, no common reference)", "Ch. 4, P1"],
    ["Clarity", "68% good, 25% acceptable, 7% poor (93% usable); count not recorded", "Ch. 4, Fig. 5"],
    ["Ambient noise", "24 dB quiet room, 35 dB ward, 42 dB community", "Ch. 4, Fig. 6"],
    ["Cost", "₱2,775 materials (v2.0); ₱4,000 fully loaded", "Ch. 4, Table 1"],
    ["Field agreement", "6 of 15 = 40%, 95% CI 19.8–64.3%, p = 0.148 vs 25% chance", "Ch. 4, Fig. 14"],
    ["Rebuilt lung model", "40.0% balanced accuracy (CI 35.9–43.5), 5-fold CV, 126 ICBHI patients; MFCC 34.0%; "
     "+5.9 points, p = 0.008; 56.3% on 230 SPRSound children", "Ch. 4, Table 2"],
    ["Per-class recall", "crackles 56%, healthy 40%, wheezing 38%, wheezing + crackles 26%", "Ch. 4, P4"],
    ["Heart timing", "S1 96.8%, S2 97.3% within 100 ms; heart rate error 3.0 BPM (CI 2.5–3.6); 189 test patients", "Ch. 4, Table 3"],
    ["Murmur", "sensitivity 66.7% (24 of 36; target 80%), specificity 97.1%, AUROC 0.96, kappa 0.70", "Ch. 4, Table 3"],
    ["Device run", "26 unique device recordings; top-class score 31–66% (median 41%); no reference labels", "Ch. 4, Fig. 17"],
    ["Response time", "connect 4.55 s; record 15.00 s; quality check 144.68 s; preprocess 20.91 s; classify 3.97 s", "Ch. 4, Table 4"],
    ["Noise test", "35.0% clean → 26.6 / 25.4 / 25.3% at 20 / 10 / 5 dB; H₀ rejected", "Ch. 4, Table 5"],
    ["Acceptance", "n = 27 (13 patients, 13 general, 1 practitioner); overall 3.95 Agree; PE 4.09, EE 4.09, "
     "FC 3.84, SI 3.63", "Ch. 4, Table 6"],
    ["Mortality 2024", "ischemic heart disease 134,074 + pneumonia 47,260 = 25.8% of 701,884 deaths", "Ch. 1"],
    ["Dates", "IRB 16 Jul 2026; SRC 17 Jul; data 20 Jul–28 Aug; physicians' ratings 29 and 31 Aug", "Ch. 1, Ch. 3"],
], [1.3, 4.0, 1.2], size=9)

# ------------------------------------------------------------------ questions
head("B. Likely questions and answers")

para("The problem and the study", size=11.5, bold=True, color=GREY, before=4)
qa("In one sentence, what is Resondi?",
   "A low-cost smart stethoscope and web application that records heart and lung sounds at fixed, guided chest "
   "sites, files each recording by site, analyses it with AI, and shows the result only after a practitioner "
   "reviews it.")
qa("What problem does it solve?",
   "A conventional stethoscope keeps no record, so a sound cannot be reviewed by a second clinician or compared with "
   "the same site at a later visit. Heart and lung disease matter here: ischemic heart disease and pneumonia caused "
   "25.8 percent of registered deaths in the Philippines in 2024.")
qa("What is the research gap?",
   "Digital stethoscopes and lung-sound classifiers exist, but there is little evidence on how one integrated "
   "prototype performs across the whole chain: standardized recording, quality control, CNN fusion classification, "
   "comparison over time and practitioner review.")
qa("What research design did you use, and why?",
   "Developmental research with quantitative evaluation. We built a working prototype and then measured its "
   "recording quality, speed, classification performance and user acceptance, without claiming clinical accuracy.")
qa("Does Resondi diagnose diseases?",
   "No. It sorts lung sounds into four acoustic patterns (normal, wheezing, crackles, wheezing with crackles) and, for "
   "the heart, gives a heart rate and a murmur flag. It does not name a disease. Every result goes to a practitioner, "
   "and the patient sees it only after review.")

para("The device", size=11.5, bold=True, color=GREY, before=6)
qa("What are the device's parts?",
   "The field build we evaluated: an acoustic chest piece and tubing, an electret microphone on a MAX4466 "
   "preamplifier, an ESP32, Bluetooth Low Energy, a MicroSD card, a 20 × 4 LCD and a 10,000 mAh power bank in a "
   "3D-printed PLA case. It records 16 kHz, 16-bit WAV files tagged with the site and time.")
qa("What is version 2.0, and was it tested?",
   "Version 2.0 uses an INMP441 digital MEMS microphone and its own Wi-Fi network instead of Bluetooth, in a "
   "173 × 80 × 70 mm case. It was not used in the evaluation. Every result in the papers comes from the field build.",
   "Figure 7 is a concept render from our 3D model, and the inside layout of the exploded view is illustrative.")
qa("How much does it cost?",
   "₱2,775 in materials for one version 2.0 unit; the sound-capture parts are the largest share at 29.2 percent. "
   "Fully loaded, with the battery protection and charging parts, a production allowance, assembly and calibration, "
   "it is ₱4,000.")
qa("Is 45 dB versus 32 dB proof that Resondi is better than a stethoscope?",
   "No. It is a 13 dB margin, about 4.5 times the amplitude, but the two were not measured against a common "
   "reference, so we call it an indicative margin. A stronger signal alone does not mean better clinical "
   "performance.",
   "Decibels are logarithmic, so you compare them by difference, never as a ratio like 45 ÷ 32.")
qa("Why PLA for the case?",
   "It is cheap and easy to print for a prototype. It softens at temperatures a closed vehicle can reach in our "
   "climate, so Chapter 5 recommends a field-grade material.")

para("The application", size=11.5, bold=True, color=GREY, before=6)
qa("How does a recording get from the device to the app?",
   "Today a phone joins the device's Wi-Fi, downloads the recording from the device page and uploads it through the "
   "app's transfer page, or the memory card is used. An automatic link is not built yet. In the field build it went "
   "over Bluetooth.")
qa("Who can see what?",
   "Patients see their own recordings and see each result only after a practitioner reviews it. A verified "
   "practitioner sees only the recordings sent to them. An administrator verifies practitioners and manages "
   "accounts. Exercise plans can start only after a practitioner with the matching specialty approves them.")
qa("What does the trend score mean?",
   "It is a 0-to-100 summary of the model's output over time. It is not calibrated, so a change in it shows a change "
   "in the model's output, not in the lungs. The app says so on the screen.")

para("The AI models", size=11.5, bold=True, color=GREY, before=6)
qa("What does the lung model do?",
   "It cuts each recording into one-second windows and computes three features: MFCCs, a spectrogram and a "
   "chromagram. Each goes through its own CNN branch, and the three are joined in a fusion layer that picks one of "
   "four sound patterns.")
qa("Is 40 percent accuracy good enough?",
   "It is modest, and we say so. With four classes, chance is 25 percent, so 40.0 percent balanced accuracy on "
   "patients the model never heard is real but weak. That is why every result goes to a practitioner; on this "
   "evidence, review is a requirement.",
   "The fusion network beat the single-branch network in all five folds, and the gain of 5.9 points was "
   "significant (p = 0.008).")
qa("The original model reported 71 to 83 percent. Why don't you report that?",
   "Those scores were inflated. The original data were not split by patient, so overlapping pieces of the same "
   "patient's audio were in both training and testing. The model was partly recognising audio it had already heard. "
   "We rebuilt it with a patient-wise split, and those old scores are not reported as performance.",
   "IMRaD Table 5 shows the effect on our own network: 39.0 percent on unseen patients, but 58.2 percent once "
   "their other breaths were in training. It is shown only to demonstrate the flaw, never as accuracy.")
qa("Why balanced accuracy instead of plain accuracy?",
   "About half of the ICBHI breathing cycles are healthy, so a model that always said \"healthy\" would look good on "
   "plain accuracy. Balanced accuracy averages the recall of the four classes, so each class counts equally.")
qa("Your field agreement was also 40 percent. Is that the same result?",
   "No. The 40 percent field agreement (6 of 15) belongs to the original model. Its interval, 19.8 to 64.3 percent, "
   "includes chance, so no conclusion is drawn from it. The 40.0 percent balanced accuracy belongs to the rebuilt "
   "model on public data.")
qa("Has the model been tested on recordings from your own device?",
   "It ran without error on all 45 stored lung recordings, 26 of them unique device recordings, but none has a "
   "reference label, so we cannot say whether its choices are correct. Scoring it on labelled device recordings is "
   "the first recommendation.")
qa("What data did you train on?",
   "ICBHI 2017 (920 recordings, 126 patients, 6,898 breathing cycles) plus SPRSound from children, for the lungs; "
   "CirCor DigiScope, children and adolescents in Brazil, for the heart. None includes Filipino patients, which is "
   "a stated limitation.")
qa("Can a \"Healthy\" result rule out a problem?",
   "No. The classifier missed most wheezes (wheezing recall 38 percent), and a result without a murmur flag cannot "
   "rule out a murmur. That is in our conclusions.")

para("The heart models", size=11.5, bold=True, color=GREY, before=6)
qa("What do the heart models do?",
   "One times the first and second heart sounds and gives the heart rate; it found about 97 percent of them within "
   "100 ms and was off by 3.0 beats per minute on average. The other flags a possible murmur.")
qa("The murmur detector missed its target. Why keep it?",
   "We set the 80 percent sensitivity target before testing and reported that it reached 66.7 percent. Its "
   "specificity is 97.1 percent. In the app, a flagged murmur gets no automatic exercise plan, and the practitioner "
   "decides.")
qa("Were the heart models tested on Resondi heart recordings?",
   "No. Only on CirCor test patients. Testing them on device heart recordings labelled by a cardiologist is a "
   "recommendation.")

para("Statistics and the hypothesis", size=11.5, bold=True, color=GREY, before=6)
qa("What was your hypothesis, and was it rejected?",
   "H₀: no significant difference in classification between clean and noise-contaminated recordings. It was "
   "rejected for the single-branch MFCC network: balanced accuracy fell from 35.0 percent to about 25 percent at "
   "20, 10 and 5 dB, which is near chance.")
qa("Why McNemar and Wilcoxon?",
   "McNemar's exact test compares the same cycles before and after noise (correct to incorrect against incorrect "
   "to correct). Cycles from one patient are not independent, so we repeated it per patient with the Wilcoxon "
   "signed-rank test. Both are Holm-adjusted, and both were significant.")
qa("Why test the MFCC network and not the fusion network?",
   "The noise test was run on the network chosen on 11 November, before the fusion network was adopted. The fusion "
   "network has not been noise-tested yet; that is a recommendation.")
qa("Why is the quality check so slow, and does it matter?",
   "It takes 144.68 seconds per recording, longer than the 15-second recording, so for seven lung sites it adds "
   "about 17 minutes. That is the main limit on speed, and making it faster is a recommendation.")

para("The survey and the physicians", size=11.5, bold=True, color=GREY, before=6)
qa("How did users rate it?",
   "27 respondents rated it 3.95 overall, which is Agree. Performance expectancy and effort expectancy were both "
   "4.09. They rated the earlier version with the original model; the current version has not been surveyed.")
qa("Your Cronbach's alpha values are low. Are the results valid?",
   "Only effort expectancy reached 0.70 (0.76). Facilitating conditions (0.59) and performance expectancy (0.51) "
   "fell below it, so we present the constructs descriptively, not as validated scales.")
qa("Research Question 7 mentions durability. Where is it?",
   "Durability was not measured; the questionnaire had no durability item. Functionality was rated only by the two "
   "physicians. Chapter 4 therefore says the answer to Question 7 is partial.")
qa("How were respondents chosen? Can you generalize?",
   "By convenience sampling, all aged 18 or over, with written consent. Because they were not randomly selected, "
   "the results describe this group only.")
qa("What did the physicians say?",
   "Two physicians rated the prototype on 29 and 31 August, mostly 3 to 4 out of 5, with lower marks from the second "
   "physician on functionality, reliability, patient safety and clinical usefulness. The first judged it useful as "
   "a supplementary tool and recommended better audio capture.")

para("Monitoring and rehabilitation", size=11.5, bold=True, color=GREY, before=6)
qa("Did you show that Resondi improves monitoring or rehabilitation?",
   "No. The functions are built and run in the app: same-site comparison, a four-week chart, AI summaries and "
   "practitioner-approved exercise plans. No participant was recorded repeatedly and no rehabilitation outcome was "
   "measured, so we report them as built, not as shown to work.")

para("Ethics, data and process", size=11.5, bold=True, color=GREY, before=6)
qa("Was the study approved?",
   "Yes. The school's Institutional Review Board approved it on 16 July 2026 as minimal risk, and the Scientific "
   "Review Committee approved the plan on 17 July. Only participants aged 18 or over took part, with written "
   "consent. The three hospital patients were recorded under an attending physician's supervision.")
qa("How did you protect patient data?",
   "Recordings are sensitive personal information under the Data Privacy Act of 2012 (RA 10173). They were stored "
   "without direct identifiers, research exports leave out personal information, and only the team had access.")
qa("Why were three research questions removed?",
   "They were in the original plan: device versus reference-dataset classification, conventional versus Resondi "
   "recording quality, and preferred instructional support. The data we gathered could not answer them, so they "
   "were removed with their hypotheses and left for the next phase. Chapter 1 says so.")
qa("The signed form and the papers give different data-collection dates. Why?",
   "The papers follow the logbook, which recorded the work as it happened (20 July to 28 August). The signed form "
   "was not changed.")
qa("Did you use AI to write the papers?",
   "Yes, and it is disclosed in the AI usage disclosure. AI (Claude) helped rebuild the models, write code and "
   "revise the papers. The fieldwork, the survey, the hardware build, the physicians' review and the original model "
   "and paper were the team's own work. Facts AI could not verify were written as \"not recorded\".")

para("If the business plan comes up", size=11.5, bold=True, color=GREY, before=6)
qa("How would Resondi make money?",
   "The device sells for ₱8,000, a platform subscription is ₱1,500 a month on the Essential tier, and a school "
   "licence is ₱30,000 a year. The tiers are a proposal; no buyer has agreed to them yet, and there is no clinical "
   "sale before FDA notification.")
qa("Is Resondi approved for clinical use?",
   "No. It is an unregistered research prototype, not approved by the Philippine Food and Drug Administration. It "
   "should be used only within an ethics-approved study and under practitioner supervision.")

# ------------------------------------------------------------------ never say
head("C. Never say, say instead")
table(["Never say", "Say instead"], [
    ["\"Resondi diagnoses pneumonia/asthma.\"", "\"It sorts sounds into four patterns; a practitioner interprets them.\""],
    ["\"The model is 71% / 83% accurate.\"", "\"Those scores were inflated by leakage. On unseen patients it is 40.0% balanced.\""],
    ["\"It is validated\" / \"clinically proven.\"", "\"It has not been clinically validated; that is the next phase.\""],
    ["\"It works on our device.\"", "\"It runs on device recordings; its accuracy on them is not yet measured.\""],
    ["\"45 dB is 40% louder than 32 dB.\"", "\"A 13 dB margin, about 4.5 times the amplitude, indicative only.\""],
    ["\"It improves rehabilitation.\"", "\"The rehabilitation functions are built but not evaluated with users.\""],
    ["\"Users said version 2.0 is good.\"", "\"Users rated the earlier version; version 2.0 was not evaluated.\""],
], [3.0, 3.5], size=10)

# ------------------------------------------------------------------ before the defense
head("D. Settle these before the defense")
for line in [
    "Ask the school whether Ms. Genelyn O. Bautista may be both a research adviser and the registered-nurse member of "
    "the Institutional Review Board. If asked before you have an answer, say that you have raised it with the school.",
    "Know which copy you are defending: the school copies in Final Papers list all three researchers; the fair copies "
    "list one author, as registered on the signed Form 1A.",
    "Agree who answers which section (device, models, survey, ethics), so two members never give different answers.",
    "Re-read Chapter 4's seven limitations. Most hard questions are answered there.",
]:
    para("•  " + line, indent=0.1, after=3)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print("wrote", OUT, "questions:", N[0])
