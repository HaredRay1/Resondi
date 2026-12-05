# Decisions only the team can make

*Collected 5 December 2026, evening, from the places they were scattered (listed at the end).* Each item gives the
question, the choices, and a recommendation. A recommendation is only a suggestion. When the team decides, write the
answer under the item, and AI can carry it through the papers or the app.

## A. The papers

### 1. The author line
- **Question:** The IMRaD and the research plan list one author (Ahnycca Krish N. Malimban) and say "the researcher".
  Chapters 1 to 5 say "the researchers".
- **Choices:** (a) one author in all papers; (b) the whole team in all papers.
- **Recommendation:** whichever matches the fair's registration. The papers must agree with each other and with the
  signed forms.
- **DECIDED 5 Dec 2026 (user): the whole team, in the school copies only.** `Final Papers/` IMRaD and research plan
  list Ahnycca Krish N. Malimban · Hared Ray A. Cabrera · Jarred Paul G. Llacuna and say "the researchers", like
  Chapters 1 to 5. The fair copies (`Ahnyccas papers/` and the compiled PDF) keep Ahnycca alone, because the signed
  Form 1A registers the fair project to her with the team-member lines blank. Made by `build/style/school_copy.py`.

### 2. The advisers
- **Question:** The IMRaD names two advisers (John Lemuel J. Noche and Genelyn O. Bautista). Chapter 3 says "the
  research adviser" (one, unnamed), and the AI disclosure also uses the singular. Genelyn O. Bautista is listed as an
  adviser and also signed as the IRB nurse.
- **Choices:** (a) name both advisers everywhere; (b) name one.
- **Recommendation:** (a), if both advised the project. Ask the school whether one person may hold both roles, and
  never edit the signed forms.
- **DECIDED 5 Dec 2026 (user): both advisers, John Lemuel J. Noche and Genelyn O. Bautista** ("our adviser name is
  John Lemuel J. Noche", "ms bautista stays"). The IMRaD already named both; Chapter 3 now does too, and the AI
  disclosure says "two research advisers". Still open: whether Ms. Bautista may also be the IRB nurse (ask the school).

### 3. The wording of Research Question 7 (acceptance)
- **Question:** Research Question 7 names five aspects of acceptance. The survey measured four UTAUT constructs, so
  the IMRaD says its answer to the question is partial.
- **Choices:** (a) keep the question and keep saying the answer is partial; (b) reword the question to the four
  aspects that were measured.
- **Recommendation:** (a). The research question was in the plan the school's review committee approved. Saying the
  answer is partial is honest; changing the question afterwards would not be.

### 4. The caption style
- **Question:** Chapters 2 and 3 format their figure and table captions differently from Chapter 4.
- **Choices:** (a) change Chapters 2 and 3 to Chapter 4's style; (b) change Chapter 4 to match Chapters 2 and 3.
- **Recommendation:** follow the school's format guide if it has one. If not, use (a), because Chapter 4 has most of
  the figures.

### 5. Citation style
- **Question:** The fair's form says MLA. Both papers use APA.
- **Recommendation:** ask the fair or the adviser which style is required before changing anything.
- **DECIDED 5 Dec 2026 (user): APA.** All the papers already use APA, so nothing changes.

## B. The app

### 6. The "Approved" badge after "Mark as reviewed" (DECIDED 5 Dec: "Reviewed", done in the app)
- **Question:** When a practitioner marks a recording as reviewed, its badge reads "Approved". This means "the review
  is done", not "the result is normal", but a patient could read it as the second.
- **Choices:** (a) change it to "Reviewed"; (b) keep "Approved".
- **Recommendation:** (a). It needs a change to the app's main text file, which must be done in the Base44 editor
  (it is too large to save through the code interface).

### 7. Same-site comparison: Essential or Clinical tier (DECIDED 5 Dec: Essential; the app's plan page and the business plan now list it there, and the AI disclosure records it)
- **Question:** On 2 November the user decided it belongs in Essential. The 6 November concept note, and the
  business plan that follows it, put it in Clinical ("₱2,900 a month, after the funded build").
- **Recommendation:** confirm the 2 November decision. Then the business plan's tier table and every mention of the
  feature must change together.

### 8. Remaining app issues (found 5 December)
- **DECIDED 5 Dec 2026 (user): "fix all remaining app issues", "keep recordings".** All fixed and saved (see
  `app-changes/app-fixes-2026-12-05b.md`); six test practitioner accounts un-verified, the two demo accounts kept. The device
  firmware still names files AUSCULTA00xx.WAV (its source is not on this computer).
For each, decide whether to fix it:
- On a recording held for further review, the top card's wording and the same-site comparison card.
- The practitioner's note is signed with a username rather than a name.
- The "Send to another practitioner" list shows real account names.
- The transfer button overflows the screen at phone width (375 px).
- Some recordings show a duration of "0s".
- The loading message "Assessing severity with AI..." and the PDF export's "Severity" label.
- The device firmware still names its files AUSCULTA00xx.WAV (the old project name). The firmware source is not on
  this computer.
- The 5 December test recordings (two public-dataset recordings on the test patient): keep them or delete them.

## C. The business plan

### 9. The 13 questions in `business-plan/GUIDE-MAP.md` ("Questions for the team")
The main ones:
- Tagline, vision and mission.
- How the founders split shares, and the seed terms: repayable from 40% of net earnings (the plan's assumption),
  share capital, or a grant.
- Business address, suppliers and payment terms.
- Each founder's achievements for the management table.
- Whether to keep the ₱12,000 for two AI lines that were already done unfunded in November, or move it.
- Tax: an accountant should check the Year 1 income tax and the 3% percentage tax.
- What happens when a facility needs more than two user accounts.

## D. Checks only the team can do

- The Department of Health facility counts used in the papers (26,504 / 2,682 / 836).
- The Filipino wording in the app.
- The signed forms: Form 1A item 10 and its dates (17 July to 20 August on the form, 20 July to 28 August in the
  logbook and papers); the Form 2C tick; the old name "Ausculta" on signed forms. Never edit a signed document.

---
**Where these came from:** `app-changes/safety-gating-2026-12-05.md` ("For the team to decide");
`app-changes/app-fixes-2026-12-05.md` ("Still open"); the AI usage disclosure, section 5;
`business-plan/GUIDE-MAP.md`; `CLAUDE-CHAT-BRIEF.md` (Part B); and the reviewer agents' findings of 5 December.
