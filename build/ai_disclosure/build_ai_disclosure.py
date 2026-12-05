"""Updated ISEF AI Usage Disclosure (Form 2A, items 1 and 1b) for Resondi, updated 5 December 2026.

Replaces the 29 August 2026 attachment ("AI Usage Disclosure — Ausculta" and "AI Prompt Log — Summary"), which
no longer describes the project: it says AI did not create, train or modify the model, quotes the leaked 71% figure,
and says the research paper was not written by AI. Written from the project's own records (git history,
HANDOFF-2026-11-10-model.md, CLAUDE.md, the build scripts) and the August attachment, which it keeps.

    python build/ai_disclosure/build_ai_disclosure.py   -> papers-support/Resondi-AI-Usage-Disclosure-2026-12-05.docx
"""
import os

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(ROOT, "papers-support", "Resondi-AI-Usage-Disclosure-2026-12-05.docx")
INK, GREY, ACCENT = RGBColor(0x1A, 0x1A, 0x1A), RGBColor(0x5A, 0x5A, 0x5A), RGBColor(0x8E, 0x2A, 0x52)

doc = Document()
st = doc.styles["Normal"]
st.font.name, st.font.size, st.font.color.rgb = "Calibri", Pt(10.5), INK
for s in doc.sections:
    s.top_margin = s.bottom_margin = Inches(0.8)
    s.left_margin = s.right_margin = Inches(0.9)


def para(text, size=10.5, bold=False, italic=False, color=INK, after=5, before=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after, p.paragraph_format.space_before = Pt(after), Pt(before)
    r = p.add_run(text)
    r.font.size, r.bold, r.italic, r.font.color.rgb = Pt(size), bold, italic, color
    return p


def head(text, size=12.5, before=9):
    return para(text, size=size, bold=True, color=ACCENT, after=3, before=before)


def bullets(items, size=10.5):
    for t in items:
        p = para("•  " + t, size=size, after=3)
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.first_line_indent = Inches(-0.15)


def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), fill); pr.append(sh)


def table(rows, widths):
    t = doc.add_table(rows=0, cols=len(widths)); t.style = "Table Grid"
    for i, row in enumerate(rows):
        cells = t.add_row().cells
        for c, (v, w) in enumerate(zip(row, widths)):
            cells[c].width = Inches(w)
            if c == 0:
                shade(cells[c], "EBD3DE")
            r = cells[c].paragraphs[0].add_run(v); r.font.size = Pt(9.5); r.bold = c == 0
    para("", after=2)


# ================================================================== PART 1: DISCLOSURE (item 1)
para("AI Usage Disclosure — Resondi", size=18, bold=True, after=1)
para("Attachment to the ISEF Student Support Disclosure Form (2A), AI Usage Disclosure, item 1. "
     "Updated 5 December 2026, evening. It replaces the attachment dated 29 August 2026, which no longer "
     "describes the project correctly (section 3), and this document's earlier versions of 14, 25 and 27 November and "
     "of the morning and late afternoon of 5 December.", size=10, italic=True, color=GREY, after=6)
para("Read this before submitting. Like the August attachment, this document was written by the AI assistant it "
     "describes, from the project's own records: the git history, the handoff notes and the build scripts. It cannot "
     "see who did what away from the computer. The research team must check every statement about its own work and "
     "correct anything wrong, in either direction.", size=10, after=4)

head("1. Was generative AI used?")
para("Yes, extensively. In August 2026 it wrote essentially all of the project's software. From 2 November to 5 "
     "December 2026 it also audited and rebuilt the machine-learning models, carried out the data analysis, revised and "
     "largely rewrote the research paper (IMRaD) and research plan in this submission, revised the team's class "
     "manuscript (Chapters 1 to 5), drafted a business plan, and tested and changed the Resondi web application.")

head("2. What tool was used")
table([
    ["Tool", "Claude (Anthropic), used through Claude Code, an agent-based coding environment"],
    ["Models", "Claude Opus 5 (August); Opus-class Claude models in November and December, including Claude Opus 5.5"],
    ["Periods of use", "28–29 August 2026; 2 November–5 December 2026"],
    ["Where the work is recorded", "The August application repository (144 commits); the Resondi project repository "
     "(116 commits, 10 November–5 December, followed by the commit that records this update) and the document "
     "folders; the Resondi web application's version history"],
    ["Separate AI agents", "On 4 and 5 December, Claude Code also ran separate AI agents (sub-agents), each assigned "
     "one task: checking one paper, drafting or checking the business plan, testing or changing the application, or "
     "retaking its screenshots. They are the same AI model; the main session read their reports before anything "
     "they produced was kept"],
], [1.7, 4.9])
para("Commits are recorded under the team maintainer's git identity because that is the configured author on this "
     "computer; their content was generated by AI, with a team member directing, reviewing, accepting and rejecting "
     "the work.", size=10, color=GREY)

head("3. Corrections to the 29 August disclosure")
bullets([
    "It said the machine-learning model was trained by the team in Edge Impulse Studio and that \"the AI integrated "
    "the exported model but did not create, train or modify it\". That is no longer true: in November AI found that "
    "model's flaw, rebuilt and retrained the lung-sound classifier, and built the heart-sound models (section 4).",
    "It said \"the model is roughly 71% accurate\". That figure came from a leaky data split: overlapping clips of the "
    "same patients fell on both sides of the train/test split, and every clip carried the patient's diagnosis. It must "
    "not be quoted. Rebuilt without the leak, the classifier now in the application scores 40.0 percent balanced "
    "accuracy in five-fold cross-validation across 126 patients, against 25 percent by chance.",
    "It listed \"the research paper and competition documents\" as not written by AI. For this submission that is no "
    "longer true: the IMRaD and research plan were revised and largely rewritten by AI in November and December, "
    "starting from the team's own paper and plan, and Chapters 1 to 5 of the class manuscript were revised by AI on 4 "
    "and 5 December, starting from the team's drafts.",
])

head("4. Which elements of the project used AI")
para("Unchanged from August (written by AI)", bold=True, after=2)
bullets([
    "The mobile application, the audio and inference pipeline, the ESP32 device firmware, the 22 instructional "
    "diagrams, the project documentation, and the literature review behind the rehabilitation content, as listed in "
    "the 29 August attachment.",
])
para("Added from November to December 2026 (produced with AI)", bold=True, after=2, before=4)
bullets([
    "Analysis of the original model: AI found the data leakage and demonstrated its effect on the same network "
    "(IMRaD Table 5).",
    "The rebuilt lung-sound classifier: per-cycle sound labels instead of diagnoses, a patient-wise split, MFCC and "
    "three-branch feature-fusion networks, the public SPRSound paediatric corpus, and five-fold cross-validation "
    "(Python and PyTorch on this computer; one retraining in the team's Edge Impulse project).",
    "The heart-sound models: S1/S2 segmentation with heart rate, and murmur detection, trained and tested on the "
    "public CirCor DigiScope dataset.",
    "The statistics and figures in both papers (Python; jamovi through the R package jmv).",
    "Software: the models exported to ONNX, their feature extraction rewritten in JavaScript and checked against the "
    "Python originals, and placed in the Resondi web application with the device Wi-Fi transfer page and the "
    "heart-sound analysis screens. Each change was published at a team member's request (13 and 14 November).",
    "Documents: the IMRaD and research plan in this submission (methods, results, discussion, tables, figures, "
    "reference checks and formatting; the research plan's revision log recorded each change until it was removed as outdated on 5 December), the list of missing items (also since removed), the "
    "compiled submission, its ISEF abstract page, and this disclosure.",
    "After 14 November: the papers' last gaps were filled (see below); a table of the lung and heart results was added; "
    "the experimentation dates were changed to those in the team's logbook, and the logbook scan was placed in the "
    "compiled submission (15 November); the old device figure was replaced with a labelled render of the team's 3D model "
    "and the text was reviewed (16 November); the IMRaD was laid out after the format of another team's paper shown by "
    "the student, without using its text, and screenshots of the Resondi application were added (18 November); the cost "
    "section (table and chart, from the team's bill of materials), the exploded view of the device with its animation, "
    "a new table style, and corrections to the figures of both papers were made (25 November). AI drew the parts inside "
    "the exploded view in Blender from the parts list; where they sit was not recorded, and the figure says that it is "
    "illustrative.",
    "26 and 27 November: a corrected cost chart and suggested wording for the team's own 83-page paper (given to the "
    "student to paste; her file was not edited); a table of every model's results by sound category; a redesign of the "
    "Resondi web application's appearance (colours, type, buttons, labels and the welcome page, plus a waveform of each "
    "recording drawn from its audio and a fix to the trend chart's axis), published at a team member's request on 27 "
    "November; a review of the student's revised compiled submission; and a revised presentation script. Two published "
    "writing and design guides for AI assistants were installed for this work: unslop (Damir Sokolovsky, CC BY 4.0) and "
    "humanizer (MIT licence), the second based on Wikipedia's guide to signs of AI writing.",
    "28 November to 2 December, the Resondi web application, each change published at a team member's request: a "
    "redesigned welcome page, step-by-step sign-up and sign-in with a mascot, a camera-guided placement prototype, dark "
    "mode; an end-to-end test of the patient, practitioner and administrator sides with fixes to the problems found; "
    "security limits (administrator sign-in lockout and an hourly cap on AI use); rebuilt guided exercises (timed "
    "programmes, an animated figure, safety rules) that run one at a time in plan order; a practitioner triage dashboard; "
    "a redesigned patient home page, plan card and history filter; and the score for each sound pattern shown behind a "
    "drop-down.",
    "4 and 5 December, the class manuscript and the final papers: a review of the team's Chapter 1 to 5 drafts (read "
    "from the team's Google Drive, which this account could only view), which still held text from other studies; "
    "revised copies of Chapters 1 to 5 in the team's own format, with Chapter 4's results and Chapter 5's conclusions "
    "written from the IMRaD; at the student's request, the three research questions the data could not answer, and "
    "their two hypotheses, removed from the chapters, the IMRaD and the research plan, with one sentence in each saying "
    "so; the citations in the chapters and papers checked against the publications on the web by AI sub-agents, a "
    "reference list of 20 sources added to the manuscript, and several citations corrected (among them the PSA 2024 "
    "death figures, now cited as 2026); three rounds of proofreading of all the final papers by AI sub-agents, with "
    "every error found corrected; the exploded view added to Chapter 4; all tables restyled; and outdated files removed. "
    "The final chapters, IMRaD and research plan are kept together in the Final Papers folder.",
    "5 December, later: at the student's request, five AI sub-agents reviewed the final papers as researchers would "
    "(methods and statistics, citations checked on the web, consistency between the papers, clinical accuracy and "
    "ethics, and writing and layout). The AI checked each finding against the papers and the result files, recomputed "
    "the numbers it changed, and corrected the papers: among others, the valve areas, a cross-validation comparison "
    "described as a tie that was 0.2 points lower, the gain credited to the fusion design that came with the added "
    "data as well, a patient-level test added beside the cycle-level one, the device actually tested described in the "
    "research plan, claims stated as their sources state them, six DOIs and a published version of a preprint, a cost "
    "table whose total row the AI's own table restyling had cut off, and page-layout faults. Questions only the team "
    "can answer were listed for the student to send to the team.",
    "5 December, the application, at the student's request after the clinical review: patients now see an AI result "
    "and any exercise plan only after a practitioner has reviewed the recording, a flagged murmur no longer gets an "
    "automatic activity plan, and practitioners can mark a recording as reviewed. An AI sub-agent made the change in "
    "the editor and saved it without publishing it, pending the student's decision (published that afternoon, below).",
    "5 December, afternoon, the papers: three further AI agents checked the IMRaD, the research plan and Chapters 1 to "
    "5 independently, each recomputing the statistics against the project's result files. They reported 1 critical, 5 "
    "important and 9 minor findings in the IMRaD; 1, 3 and 16 in the research plan; and 1, 5 and 11 in the chapters. "
    "After the student approved (\"yes, fix the paper findings too\"), a fixer agent checked each of the 47 findings "
    "against the papers and the result files and applied them through the papers' build scripts. Examples: the "
    "original classifier is now described as trained on patient-level condition labels; the cross-validation gain is "
    "credited to the fusion design and the added SPRSound data together, since the runs cannot separate them; the SPRSound rebalancing is stated correctly "
    "(healthy windows capped at the 11,574 in the ICBHI training set, leaving 20,590 windows); the noise-test wording; "
    "sample standard deviations instead of population ones; the Wilcoxon test added to Chapter 3; the field-build "
    "microphone in the research plan; and the time frame given as July to December.",
    "5 December, afternoon, a business plan (Final Papers, Resondi-Business-Plan-2026-12-05, 27 pages): an AI agent "
    "drafted it from 14 photographs of a school business-plan template supplied by the student, following the "
    "template's sections and suggested tables, and imported every money figure from the team's finance model rather "
    "than retyping it. Two AI reviewer agents checked it, one for its numbers and one for its claims and its fidelity "
    "to the template, and an AI agent applied about 40 fixes at the student's request (\"fix the fixes in the "
    "business plan\"). The AI drafted the vision, mission, tagline, Year 1 operating assumptions and the balance-sheet "
    "treatment of the seed funding; the plan marks each of these as a draft or an assumption. Two choices were made by "
    "the AI and are labelled in the plan for the team to confirm: the ₱18,000 cloud line is counted once, not as a "
    "separate expense as well; and same-site comparison stays in the Clinical tier, as in the concept note, pending "
    "the team's confirmation. The team then decided (5 December) that it belongs in the Essential tier, and the "
    "plan was changed to match. Details the project has no record of (street address, suppliers, payment terms, share "
    "split, seed terms and others) are written as \"not recorded\" and listed for the team.",
    "5 December, afternoon, testing and publishing the application: AI agents tested the saved change on the preview "
    "as the test patient and the test practitioner, with the student signing in to each account herself. They "
    "created test data: two recordings from public datasets (ICBHI lung recording 149_1b1_Al and CirCor heart "
    "recording 49627_AV) uploaded on the test patient and reviewed by the test practitioner. The patient side passed, "
    "and a flagged murmur got no plan. \"Mark as reviewed\" failed on the preview, because the preview called the "
    "published, older review function. At the student's decision (\"keep needs review hidden\"), an AI agent added a "
    "rule that a recording whose latest review asks for further review stays hidden from the patient, while the "
    "practitioner's note is still shown. The student said \"publish\", and the change went live at 14:24 Philippine "
    "time; \"Mark as reviewed\" then worked on the live application, and the test patient saw the reviewed results "
    "and notes. At the student's request (\"finish it\"), an AI agent completed the heart same-site comparison "
    "(heart rate and murmur flag, with \"Result after review\" before review); it was published at 15:21. The 2 "
    "December version is kept as a restore point.",
    "5 December, afternoon, screenshots: an AI agent retook the application screenshots in IMRaD Figures 13 to 15 and "
    "Chapter 4 Figures 10 to 12 from the published application with the test accounts, masking names, age, sex and "
    "file names; the administrator panel was left out.",
    "5 December, evening: at the student's request (\"fix 1-3\" and \"also fix the AUSCULTA file name on the transfer "
    "page\"), AI changed four pieces of wording in the application. The lung result label \"Severity · Normal\" became "
    "\"No abnormal sound flagged\" or \"AI flag · Low/Medium/High\". The Trends page's \"Change · Improving\" became "
    "\"Score change · Higher score\", with a line saying the score does not show whether the lungs are better or worse. "
    "The AI-written paragraph is now headed \"AI notes on this recording\" and marked as not a diagnosis, and its "
    "instructions limit it to what was flagged in that recording. The transfer page no longer quotes a file name with "
    "the former project name. The student said \"publish\", and the change went live at 18:29 Philippine time. AI then "
    "retook three screenshots (the transfer page, the Trends page and the practitioner's patient record) and rebuilt "
    "IMRaD Figures 14 and 15 and Chapter 4 Figures 11 and 12.",
    "5 December, late evening: at the student's decisions, AI carried the team's answers through the papers. Chapter 3 "
    "names both research advisers; the school copies of the IMRaD and the research plan (Final Papers) list the whole "
    "team as authors, while the fair copies keep the single author registered on the signed Form 1A; the business plan "
    "puts same-site comparison in the Essential tier. At the student's request (\"fix all remaining app issues\", "
    "\"keep recordings\"), AI changed the application: a recording's status reads \"Reviewed\" instead of "
    "\"Approved\" after \"Mark as reviewed\"; a held recording says \"Result on hold\" and no longer shows the "
    "same-site comparison; older notes show the practitioner's verified name; the History page's PDF now follows the "
    "review rules and lists only approved exercises; and smaller wording and layout fixes. These changes were saved "
    "and checked on the preview; they go live only when a team member says \"publish\". At the student's choice, "
    "six test practitioner accounts were set back to unverified, so only the two demonstration accounts appear "
    "when a patient chooses a practitioner; no account or recording was deleted.",
    "Earlier in November (2–9 November): business-competition documents (concept note, pitch script, question bank), "
    "revisions of Chapters 1 to 3 with a revision log, unsigned re-issue copies of the physicians' certificates under "
    "the new project name, and the blinded set of 25 heart recordings prepared for a cardiologist's review. The names "
    "on the signed certificates were not changed.",
])
para("Not done by AI, to the team's knowledge (the team must confirm)", bold=True, after=2, before=4)
bullets([
    "The fieldwork: recordings made with the device, the acceptance survey, the interviews, the consent forms and the "
    "permission letters.",
    "The physicians' review of the reference recordings, and the instrument validation.",
    "The hardware design and physical build, the original model trained in Edge Impulse Studio in August, and the "
    "original research paper and research plan that the November revisions started from.",
    "The facts about the fieldwork in the papers. Where the team had not supplied one, AI left a visible "
    "note marked to be filled rather than invent it. Facts filled on 14 November came from the team's own signed forms and certificates, "
    "and on 15 November from the team's answers and the original research paper. At the student's request, the last "
    "four notes were filled on 15 November from the earlier papers and Edge Impulse's default settings, or by stating "
    "that the detail was not recorded; the to-do list asks the team to check them.",
])

head("5. What AI did not decide")
bullets([
    "Publishing changes to the live application: each publish was requested by a team member. On 5 December the "
    "student said \"publish\" before each of the three releases.",
    "The rule that a recording whose latest review asks for further review stays hidden from the patient: the "
    "student's decision (\"keep needs review hidden\").",
    "Which of the reviewer agents' findings to fix in the papers and the business plan: the student approved the "
    "fixes.",
    "The team's decisions of 5 December: APA citation, both research advisers, the whole team as authors in the "
    "school copies, \"Reviewed\" as the status after \"Mark as reviewed\", same-site comparison in the Essential "
    "tier, and keeping the test recordings. Left with the team: the wording of research question 7 and the "
    "caption style.",
    "Placing the heart-sound models in the application before they were tested on the device: the team's decision; "
    "both papers disclose that this reverses the order the plan had set.",
    "The leaky-split comparison: run at a team member's request; AI declined to present its scores as the model's "
    "accuracy and reported them only as a demonstration of the flaw.",
    "Which source to cite for Park et al. (2025): AI proposed the most likely match and the team chose it.",
    "Removing the three unanswered research questions and their hypotheses, including from the research plan the "
    "school's review committee had approved: the student's decision. AI pointed out that the signed review approved "
    "the eleven-question plan and that both papers would need to say what was removed.",
    "Settling counts AI could not verify: the student chose fourteen model versions in the IMRaD and the ICBHI counts "
    "(793 of 920 recordings) for the plan's description of Tariq et al. (2022).",
    "The answers to the ISEF abstract page's own-work, display-board and certification questions (2, 5 and 6), which "
    "are left for the student.",
])

head("6. Honest limitations")
bullets([
    "The lung classifier scores 40.0 percent balanced accuracy on unseen patients and has not been tested against "
    "labelled recordings from the Resondi device.",
    "The heart-sound models were tested only on the CirCor recordings of Brazilian children; murmur sensitivity was "
    "66.7 percent, short of the 80 percent target.",
    "Nothing has been clinically validated. Every result in the application is a screening aid for a practitioner.",
    "Open issues in the application: the fixes of 5 December, late evening, were saved but not yet published when "
    "this was written; the device itself still names its files with the former project name (its firmware source is "
    "not on the computer used); and the AI-written notes saved before the evening of 5 December keep their older, "
    "stronger wording.",
])

# ================================================================== PART 2: PROMPT LOG SUMMARY (item 1b)
doc.add_page_break()
para("AI Prompt Log — Summary (updated)", size=18, bold=True, after=1)
para("Attachment to the ISEF AI Usage Disclosure form, item 1b. Updated 5 December 2026, evening. It covers the work from 2 "
     "November to 5 December; the August summary still describes the August sessions. The form permits a summary where the full log is "
     "unavailable. The full transcripts exist and can be exported from Claude Code if the fair requires them.",
     size=10, italic=True, color=GREY, after=6)

head("Shape of the work")
para("One team member directed the work in conversation over several sessions between 2 November and 5 December 2026. The AI "
     "ran analysis and training scripts on this computer, edited the web application through its developer interface, "
     "and occasionally handed a narrow search to a sub-agent. On 4 and 5 December it ran separate AI agents more "
     "widely, each assigned one task (checking one paper, drafting or checking the business plan, testing or changing "
     "the application, retaking screenshots), and read their reports before keeping their work. A team member "
     "approved, redirected and rejected the work throughout.")

head("What was asked, in sequence")
bullets([
    "2–9 November: prepare and correct the business-competition documents; revise Chapters 1 to 3; check what the "
    "lung model actually does. Response: the model's reported 71 to 84 percent came from a leaky split.",
    "9–12 November: rebuild the lung model with sound labels and a patient-wise split, try feature fusion, add the "
    "SPRSound corpus, and confirm the result by five-fold cross-validation (40.0 against 34.0 percent).",
    "13 November: put the rebuilt model in the application; add a page for moving recordings from the device over "
    "Wi-Fi; revise the IMRaD and research plan with the results.",
    "13–14 November: make heart-and-lung versions of both papers for the regional fair, without the financial "
    "requirement; run the leaky split as a labelled demonstration; train heart-sound models and add their results; put "
    "them in the application and publish it.",
    "14 November: make the Results answer every research question and objective; list what is still missing; fill "
    "what the team's Drive folders could answer; compile the submission; update this disclosure.",
    "15–16 November: leave no gap in either paper and make them ready to submit; add the lung and heart results table; "
    "put in the logbook scan and use its dates; replace the old device figure and review both papers.",
    "18 November: use the format of another team's paper for the IMRaD and add the application's screens. A team member "
    "signed in to the application as each kind of user; the AI took the screenshots and masked the names.",
    "25 November: show the budget and the tables the way page 9 of the team's own full paper does; make an exploded view of "
    "the device's parts; add the cost section to the research plan; correct the figures of both papers; update this "
    "disclosure.",
    "26–27 November: correct the 83-page paper's cost chart; make a table of every model's results; redesign the "
    "application's look with the unslop guide and publish it; check the student's revised compiled submission; revise "
    "the presentation script, with every change shown to the student before it is applied.",
    "28 November to 2 December: redesign the welcome and sign-in pages after a banking app the student liked; test the "
    "whole application as each kind of user and fix what failed; rebuild the guided exercises and make them run in "
    "order; add a practitioner dashboard; redesign the patient home page; bring back the score for each sound pattern; "
    "publish each change when asked.",
    "4 and 5 December: check the team's Chapter 1 to 5 drafts and list the mistakes; make the changes in the team's "
    "format; remove the questions that had no answers; check the facts and citations on the web; put the final "
    "chapters, IMRaD and research plan in one folder; check them for remaining errors three times and fix everything "
    "found; add the parts breakdown to Chapter 4; restyle the tables; remove outdated files; update this disclosure.",
    "5 December, later: run AI agents that act as researchers to check the final papers, fix everything they found, "
    "and list what only the team can answer.",
    "5 December, afternoon: check the IMRaD, the research plan and the chapters once more with one agent each, and "
    "\"yes, fix the paper findings too\"; write a business plan laid out after the 14 template pages the student "
    "photographed, then check it and \"fix the fixes in the business plan\"; test the app's safety change as the test "
    "patient and the test practitioner, \"keep needs review hidden\", \"publish\"; finish the heart same-site "
    "comparison (\"finish it\") and publish it; retake the app screenshots in the papers; update this disclosure.",
    "5 December, evening: commit and push everything; \"fix 1-3\" of the screenshot findings and \"also fix the "
    "AUSCULTA file name on the transfer page\"; \"publish\"; retake the affected screenshots and rebuild the papers.",
    "5 December, late evening: keep APA format; name both advisers (\"ms bautista stays\"); \"whole team for the "
    "author line\" in the school copies only; \"fix all remaining app issues\", \"keep recordings\", keep the two "
    "demonstration practitioner accounts; move same-site comparison to Essential in the business plan; update this "
    "disclosure.",
])

head("The instructions that shaped the work")
bullets([
    "Report the honest number, even when it is unflattering: 40 percent, not 71 percent; 66.7 percent, not 80.",
    "Never present invented data as real, and never describe a screening result as a diagnosis.",
    "Leave a visible gap rather than guess a fact only the team holds.",
    "Keep personal details out of shared documents, and ask before publishing anything.",
])

head("What the AI refused or escalated rather than decide")
bullets([
    "Presenting the score from a split where test patients also appear in training as the model's accuracy. It was "
    "run instead as a labelled demonstration of the flaw.",
    "Inventing fieldwork facts (raters, microphone, recruitment and others) that no record held. They were left as "
    "visible notes marked to be filled until the team answered them; where no earlier paper held a detail either, the IMRaD now says "
    "it was not recorded.",
    "Editing the names on the signed physicians' certificates.",
    "Entering passwords into any website, and publishing the application without a team member's request. During "
    "the 5 December test the student signed in to each test account herself.",
    "Ticking the student's own certifications on the ISEF abstract page.",
    "Getting past a website's bot check: when the Philippine Statistics Authority's site blocked automated reading, the "
    "citation was built from what could be confirmed, and the team was asked to confirm the release date by hand.",
    "Editing the team's Google Drive chapters, which this account could only view: revised copies were made instead.",
    "Ending other programs on the computer: leftover WPS Office processes were ended only after the student allowed it.",
])

head("Corrections the AI made to its own errors")
bullets([
    "It told the team the papers had been uploaded to Google Drive, but Drive for desktop had paused syncing; it "
    "found and reported this on 14 November.",
    "A command meant to change two numbers in a notes file changed every \"3\" to \"1\"; the file was restored from "
    "git and edited again.",
    "A figure for the device recordings was misstated and corrected to a median of 41 percent.",
    "Figure and table numbers went out of step after insertions and were renumbered and checked.",
    "On 18 November it reported that the IMRaD's pages flowed well. Three figure captions were on the page before their "
    "pictures and most captions were indented; found and fixed on 25 November.",
    "Its figures held mistakes it had not caught: the hardware diagram showed the version 2.0 parts (a digital "
    "microphone and Wi-Fi) instead of the field device's electret microphone and Bluetooth; the fusion-network diagram was titled \"as Built\" but said \"Planned\" and named the wrong "
    "spectrogram; one validation chart left out a configuration listed in its table and did not start its bars at zero; "
    "labels overlapped in others. Corrected on 25 November.",
    "The research plan said the INMP441 microphone delivers 16-bit samples; it outputs 24-bit samples, which the device "
    "stores as 16-bit. Corrected on 25 November.",
    "A results summary said the heart results were \"unchanged\" through the application's audio path; they are almost "
    "unchanged (murmur sensitivity 69.4 against 66.7 percent), and it now says so.",
    "On 4 December it changed research question 5 to \"smart-stethoscope Wi-Fi connection\" to match the plan, then "
    "found that the device actually tested connected over Bluetooth, and changed it to \"smart-stethoscope connection\" "
    "in every paper.",
    "It had written \"126 adults\" and \"31 adults\" for the ICBHI patients; ICBHI includes children, and the papers now "
    "say \"patients\". It had also written that the original model was \"trained on leaked data\"; the flaw was in how "
    "its data were split, and the wording now says so.",
    "The papers said every result goes to a practitioner, that the practitioner can modify the AI's label, and that a "
    "zone-level rule layer runs; the application does none of these. The papers now describe review as it works and "
    "the rule layer as a design. Found by the AI's own proofreading on 4 and 5 December.",
    "Research question 6 and its hypothesis named the fusion model, but the noise test used the single-branch MFCC "
    "network on lung recordings; the question and hypothesis now say \"the CNN classification model\" and \"lung sound "
    "recordings\", and the papers note that the fusion network has not been tested under noise.",
    "Its table restyling on 5 December made the IMRaD's cost table too tall for its page, so the total row was cut off; "
    "found by the reviewing agents and fixed the same day.",
    "The first draft of the business plan held errors in its own numbers and claims; the two reviewer agents found "
    "them and about 40 fixes were applied on 5 December.",
    "The heart segmentation training plan proved too slow and was cut from three seeds to one, recorded in the "
    "training script before any test patient was scored.",
])

head("Personal information")
para("No fieldwork audio was sent to an AI service. To test the models, the AI read recordings stored in the "
     "Resondi application without copying any personal details from them. On 14 November it read the team's ISEF "
     "forms, certificates and letters to fill facts in the papers. The only personal details it copied into the papers "
     "are the names of the two research advisers and the consultants, which the fair requires on the IMRaD cover page. Phone "
     "numbers and e-mail addresses were kept out of every document it wrote; the compiled submission holds them only "
     "because it contains the team's signed forms. On 15 November it read the scanned logbook. On 18 November it saw "
     "patient, practitioner and administrator pages of the application while a team member was signed in; the names, the "
     "age and the file name shown on them were masked before the pictures went into the IMRaD, and the unmasked "
     "screenshots are kept only in a private folder on this computer. Whatever the AI read or saw in this way was "
     "processed by the AI service. On 27 November it read the student's revised compiled submission, including its "
     "appendices (interview transcripts and survey responses), to check it for errors; nothing from them was copied into "
     "any other document. On 4 December it read the team's Chapter 1 to 5 drafts from Google Drive; one draft held another "
     "study's participant details, which were deleted from the revised chapter and copied into no other document, and "
     "the downloaded drafts are kept only in a private folder on this computer. To check citations, AI sub-agents "
     "searched the web for the cited publications; no personal details were sent. On 5 December the application was "
     "tested only with the team's test patient and test practitioner accounts and two recordings from public research "
     "datasets; the screenshots retaken for the papers come from those accounts, with names, age, sex and file names "
     "masked. The business plan names only the three founders, and gives no e-mail address or phone number.")

import os as _os, sys as _sys  # house style: Times New Roman 11, justified, consistent indents (14 Nov)
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "style"))
import house_style  # noqa: E402
print("  house style:", house_style.apply(doc))
doc.save(OUT)
print("wrote", OUT)
