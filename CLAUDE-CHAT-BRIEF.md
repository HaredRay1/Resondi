# Resondi: current state, for a Claude chat session (15 November 2026, kept current to 20 December 2026)

This is a one-file summary of the whole project, written on 15 November 2026 from the project folder. It is the
**newest** status file. Where it disagrees with `CLAUDE.md` or `HANDOFF-2026-11-10-model.md`, this file wins. On
what the papers say, the papers themselves are the final word.

Keep it current: any Claude Code session that changes the project's state updates this file too (see
`START-HERE-PROMPTS.md`).

---

## 1. The project

- **Resondi** is an AI-assisted smart stethoscope with a web platform. It is a screening aid that gives
  decision support; it never gives a diagnosis, and a licensed practitioner confirms every result.
- **The device** is built on an ESP32. It records lung sounds at **7 guided sites** (six lung fields plus the
  trachea) and heart sounds at **5 sites** (the four valve points plus Erb's point).
  - Recording format: 16 kHz, 16-bit mono WAV, 15 seconds per recording, saved to a microSD card.
  - The device raises its own Wi-Fi network and serves its own page at `192.168.4.1`.
- **The platform** is a Base44 web app at `resondi.base44.app`, in English and Filipino. It stores each recording
  against a patient and a site, runs the AI models in the browser, and shows each result to a practitioner, who
  confirms or changes it.
- **Getting recordings from the device to the platform:**
  - On the microSD card, carried by a person.
  - Since 14 November, also by a phone that joins the device's Wi-Fi, downloads the recordings and uploads them
    through the app.
  - The automatic gateway between the two is **not built**.
- **Team Wheezards**, Puerto Princesa City National Science High School, Palawan.
  - Founders: Ahnycca Krish N. Malimban, Hared Ray A. Cabrera and Jarred Paul G. Llacuna.
  - **Ahnycca is the sole author** of both papers below.
- **Credits on the papers:**
  - Research advisers: John Lemuel J. Noche and Genelyn O. Bautista.
  - Qualified scientist: Bemsor T. Caabay, MSc.
  - Consultants: Dr. Kenneth Wilson O. Lim, Dr. Sonia A. Ulanday and Dr. Riza Cornelle C. de la Bajan.
- **History:**
  - The team won the PSC XI regional round (a business competition) on 26 October 2026. That competition is over.
  - **The current work** is the research plan and the IMRaD paper for the **Regional Science and Technology Fair
    (RSTF)**.
- **Approvals and dates:**
  - IRB approval: 16 July 2026.
  - SRC approval: 17 July 2026.
  - Data collection: 20 July to 28 August 2026 (the logbook's start and end of experimentation; both papers changed to these dates on 15 Nov at Ahnycca's request; the signed Form 1A still says 17 July to 20 August).
  - Physicians' certificates: 21 August 2026.
  - SRC review form, signed "Qualified": 5 November 2026.

## 2. The papers (folder `Ahnyccas papers/`)

**27 Nov: the app was redesigned with the unslop skill and PUBLISHED (user).** Pink background kept, Nunito only, neutral shadows, 12 px buttons, no capital labels, site markers in the history, the chest diagram on the Welcome page, the trend chart's cut-off axis fixed, greetings and the slogan replaced (English and Filipino). Restore point `6b0986f012fe3b837ac6627f`; details in `app-changes/unslop-redesign-2026-11-27.md`. The IMRaD's app figures (13-15) show the old look, and the AI disclosure stops at 25 Nov. The unslop skill is installed in `~/.claude/skills/unslop`; the humanizer skill the user asked about is github.com/blader/humanizer (not installed).

**28 Nov, app (PUBLISHED 09:22 UTC):** new welcome page after the Maya app's layout (rose colours, animated example card, tiles) and a camera-guided placement PROTOTYPE at `/guide/camera/lung|heart` (MediaPipe pose on the phone; site positions estimated from adult proportions; never checked against physician-marked sites; nothing from the camera saved). App renamed Resondi in Base44 with the R logo. Security check against a 7-point list found two gaps not yet fixed (admin password attempts unlimited; paid AI calls unlimited). Details: `app-changes/welcome-and-security-2026-11-28.md`.

**28 Nov, end of day (PAUSED here):** security limits live (5 admin password tries / 15 min; 40 AI calls / user / hour); an end-to-end test as patient, practitioner and admin in Chrome on the preview found 16 problems, 14 fixed and PUBLISHED 14:44 UTC (checkpoint `6b0ae8bf2f74aad6b72e82be`); #7 ("AUSCULTA" emails, paid plan) and #9 (heart exercises suggested before review) left for the team. The heart rate was checked against CirCor's own beat marks (128 vs about 132 BPM). Open: delete the test data or not. Details: `app-changes/end-to-end-test-2026-11-28.md`. The live site is blocked in this PC's Edge by Microsoft Family Safety; test on the preview in Chrome.

**28 Nov, later (PUBLISHED):** Tibok the stethoscope mascot, step-by-step sign-up and new sign-in (10:43 UTC), then dark mode (10:56 UTC, checkpoint `6b0ab34d0feca7058636b40e`); see `app-changes/tibok-and-signup-2026-11-28.md`. **Obsidian:** the project folder is now an Obsidian vault (`.obsidian/` settings; notes in `notes/`, start at `notes/Resondi Home.md`); keep the hubs current when the state changes.

**30 Nov, app (PUBLISHED 30 Nov 22:31 UTC, checkpoint `6b0df94b7eef7c0e6261134c`):** exercises rebuilt, and the practitioner dashboard is now a triage queue.
- 12 exercises, each with its own timed program and a jointed animated figure: breathing, warm-ups, marching, walking, brisk-walk intervals, jogging in place, and Couch to 5K walk-jog.
- The player has a safety check, voice cues, an "I don't feel well" stop and an effort rating.
- Plan rules: a heart plan offers jogging only after the heart analysis with no murmur flagged and a normal resting rate; age 65+ gets brisk walking.
- Every source was checked.
- Tested as patient and practitioner on the preview.
- Restore point before it: `6b0d83fa15492bb7c6c2254d`.

**1 Dec, app (PUBLISHED 1 Dec 10:06 UTC, checkpoint `6b0e9c2db3b5ab11e28a5725`):** patient screens redesigned.
- The dashboard opens on "Today" with a "Your exercises" card: the approved exercises with animated figures, a 7-day strip, and this week's sessions and minutes.
- Two compact record buttons.
- The wrong "Pending Review" badge, the fake waveform and the empty lung card shown beside recordings are gone.
- History has an All / Lung / Heart filter, day groups and a smaller PDF button.
- Restore point before it: `6b0df94b7eef7c0e6261134c`.
- Details: `app-changes/patient-redesign-2026-12-01.md`.
- Next: the Trends page, the long recording page, the profile.

**5 Dec, app safety gating (PUBLISHED 14:24 PHT, checkpoint `6b13adbf9fbff20da433c84c`; then 15:21 PHT, checkpoint `6b13bab4df591e6add680b15`, the live version; restore point `6b0f3dcecbe47abde5451301`):** after the clinical reviewer's finding (user: "for the app safety, change the app"), patients see AI results and exercise plans only after a practitioner reviews the recording; a flagged murmur gets no automatic activity plan; practitioners can "Mark as reviewed". A recording whose latest review asks for further review stays hidden from the patient, with the practitioner's note shown (user: "keep needs review hidden"). The heart same-site comparison now shows heart rate and the murmur flag ("Result after review" before review). Tested by AI agents as the test patient and test practitioner (the user signed in each time): patient side, murmur no-plan, Mark as reviewed (on live; it fails on the preview, which calls the published functions) and patient release all PASS. Test data: ICBHI 149_1b1_Al and CirCor 49627_AV on the test patient. Open: "Severity · Normal" label on lung results; Trends "Improving" wording; held page's top card and comparison card; "Approved" badge after Mark as reviewed; old "AUSCULTA" example file name on the transfer page; AI observations worded too strongly. `app-changes/safety-gating-2026-12-05.md`.

**20 Dec, modern web pass on the app (PUBLISHED 20 Dec 20:45 PHT, checkpoint `6b27c64056e81a43b1b40f2b`, restore `6b264b1b`):** Google Chrome's
`modern-web-guidance` skill applied: contrast, text size, page titles, labels, keyboard use, faster History screen, one font.
The 19 Dec motion work went live with it. Accessibility check on 35 page views: 238 flagged
spots before, 43 after, all white on the brand pink (the user decides whether to darken it to `#DC1A6E`). Never say the app
"meets WCAG": only an automated check was run. Details: `app-changes/modern-web-pass-2026-12-20.md`.

**20 Dec, interactive 3D page of the version 2.0 prototype:** `interactive/Resondi-Prototype-3D.html`, one offline file
made with the `visualize` skill. It opens the device into 13 parts (what each does, and its cost from `bom_v2.py`, total
₱2,775) and follows a recording in seven steps. The page says that version 2.0 was not the build evaluated in the study
and that the inside layout is illustrative. Builder: `build/interactive/build_device_page.py`. Not published online.

**19 Dec, seven-expert review, checks and app fixes:**
- **Review:** seven AI reviewers (hardware, ML, statistics, clinical/regulatory, health-IT, academic, health economics) read the final papers; findings and panel answers are in `papers-support/Resondi-Expert-Review-2026-12-19.md`.
- **Checks** (`model-rebuild/results/review-checks-2026-12-19.md`):
  - Heart results hold without the 18 CirCor 'twin' test patients (murmur sensitivity 67.7%, heart-rate error 3.1 BPM).
  - The children's figure does not hold: scored as the app does (ICBHI normalisation), the app's model reaches 36.7%, not 56.3%, with Healthy recall 3%.
  - Kappa is 0.185 (slight); always answering Healthy gives 52.8% plain accuracy.
- **App** (`app-changes/review-fixes-2026-12-19.md`, checkpoint `6b264743af531426ca9f7d59`):
  - `assessSeverity` no longer calls an AI language model and uses no patient data. It is live, because backend functions go live on save.
  - Admin can be granted only to IDs in the `ADMIN_USER_IDS` secret, which is not set, so nobody new can become admin. Live.
  - The two demo practitioners were set to pending, so no verified practitioner remains. Live.
  - The patient page stops sending history.
- **PUBLISHED 19 Dec 17:15 PHT** (user: "publish"): checkpoint `6b264b1bba1cf2f3a33d933e` holds the 5 Dec late-evening fixes plus today's page change and a build fix. Restore point `6b13e78b`.
- **Paper fixes are proposed, not applied:** `papers-support/Paper-Fixes-Proposed-2026-12-19.md` (18 items; the user picks which to apply).

**19 Dec, front-end motion (PUBLISHED 20 Dec 20:45 PHT inside `6b27c640`):** four agents gave Tibok a new animation engine (13 moods, pointer follow, tap reaction, heartbeat) and added purposeful motion to the patient, welcome/auth/shell and practitioner/admin screens. Tibok never reacts to a result. The welcome example card now says "Status: Sent for review" instead of "Pattern: Healthy" (user's choice). See `app-changes/frontend-motion-2026-12-19.md`.

**5 Dec, five-reviewer check of the final papers:** methods, citations, consistency, clinical/ethics, writing; every finding verified and fixed (`build/style/fixes_2026_12_05.py`); team questions listed for the student.

**5 Dec, afternoon:**
- **Second paper check:** three agents (IMRaD; plan; Chapters 1-5) found 1/5/9, 1/3/16 and 1/5/11 (critical/important/minor); all 47 verified and fixed (user: "yes, fix the paper findings too"; `build/style/fixes_2026_12_05b.py`). Final Papers: IMRaD 41 pages, plan 76, chapters 10/48/14/19/8.
- **Business plan:** `Final Papers/Resondi-Business-Plan-2026-12-05` (27 pages), AI-drafted from the 14 template photos the user supplied, every peso figure from `build/finpack/model.py`, checked by two reviewer agents, about 40 fixes. Vision, mission, tagline, Year 1 operating assumptions and the seed's balance-sheet treatment are AI drafts, marked as such; same-site comparison moved to the Essential tier (team decision, 5 Dec late evening); unknowns written "not recorded". `business-plan/README.md`, `business-plan/GUIDE-MAP.md` (team questions).
- **App screenshots** in IMRaD Figures 13-15 and Chapter 4 Figures 10-12 retaken from the published app (test accounts, masked; administrator panel dropped).
- **AI usage disclosure** updated to the evening of 5 Dec (10 pages, also in `Final Papers/`); compiled PDF **216 pages**.
- **5 Dec evening, app wording fixes (PUBLISHED 18:29 PHT, checkpoint `6b13e78b973ff864fc0a6722`, the live version; restore `6b13bab4`):** "Severity · Normal" became "No abnormal sound flagged" / "AI flag · Low/Medium/High"; Trends "Change · Improving" became "Score change · Higher score" with a note that the score does not show lung health; "Relevant Observations" became "AI notes on this recording" (not a diagnosis) and the `assessSeverity` prompt now writes screening language; the transfer page no longer quotes AUSCULTA0012.WAV (the device firmware still names its files that way). Three screenshots retaken (`*-2026-12-05b.png`); IMRaD Figures 14-15 and Chapter 4 Figures 11-12 rebuilt. See `app-changes/app-fixes-2026-12-05.md`.

**2 Dec, app (PUBLISHED 05:36 PHT, checkpoint `6b0f3dcecbe47abde5451301`; restore point `6b0e9c2db3b5ab11e28a5725`):**
- A drop-down shows the model's score for each of the four sound patterns, captioned "Model score (not accuracy)". It is on the patient recording page, the practitioner review card and the exam summary.
- A plan's exercises now run one at a time and in order. Exercise N starts only after the earlier approved ones are completed today, and a "Next" button follows each finished one.
- Details: `app-changes/scores-and-exercise-order-2026-12-02.md`.
- Details: `app-changes/exercises-rebuild-2026-11-30.md`.
- **Lesson:** saving a Base44 function file does not deploy it; use `coding/redeploy-function`.
- **Work browser:** Claude now tests in its own Chrome (port 9334, launcher `C:\ClaudeWorkBrowser\start-work-browser.ps1`), never the Claude in Chrome extension; see `notes/Work browser.md`.

**28 Nov: the presentation script** was revised into the Google Doc `revised_script` (three speakers, SDG 3, 4 and 9, S-O-U-N-D acts after the AlagaVax format, with the model results); copy and link in `script-rstf/`.

**27 Nov, correction from the signed forms:** the physicians' instrument validation ratings are 4, 4, 4, 4, 3 (Dr. Lim, 29 Aug; practitioner items 4, 4, 4, 3, 3) and 3, 2, 3, 4, 2 (Dr. Ulanday, 31 Aug; 3, 3, 4, 2, 2), not "5 of 5" as both papers had said since 14 Nov; Dr. Lim's expert comparison form judged the conventional stethoscope clearer and Resondi useful as a supplementary tool. Both papers corrected; IMRaD Methods now say seven procedures. The student's own revised compiled submission (197 pages, 27 Nov) was reviewed: `Downloads\Resondi-private\paper-check\REVIEW.md`.

**25 Nov: cost section, exploded view and new table style in the IMRaD (user).** Research Question 2 has the parts figure (Figure 11), the cost table (Table 2) and the pie chart (Figure 12), laid out like page 9 of the 83-page paper. The cost items are in `build/fig/bom_v2.py`: the VER 2.0 BOM with the PLA casing (300) instead of PETG (400), which adds up to exactly 2,775; the file stops if it does not. Every IMRaD table is now three-line (heavy rule above and below, one under the heads), with "Table N." and its title centred above. Figures and tables each sit in one borderless row that may not split, because Word ignores keep-with-next in the two-column layout: the 18 Nov version had three captions on the page before their pictures. Later numbers moved: the leakage demonstration is IMRaD **Table 5** (was 4), heart models Table 6, model summary Table 7; app screens Figures 13-15, heart rate Figure 20, device run Figure 22. IMRaD 39 pages, compiled PDF 205. Exploded view: `build/dev2/render_layers.py` (Blender, about 20 minutes) then `compose_exploded.py [--video]` -> `figures/Resondi-Exploded-View.png` (paper), `-Dark.png` (1080 x 1920) and `.mp4`; internal parts and their positions are illustrative (not recorded), never present them as the real layout. Open: the 83-page paper's cost pie does not add up (2,344.47 against its table's 2,094.47) and lists a MAX9814 where the team said MAX4466. **25 Nov, later: research plan, figures and AI disclosure (user).** The plan's Research Question 2 has the parts figure (Figure 6), the cost table (Table 8) and the pie chart (Figure 7), so its Tables 8-22 became 9-23 and Figures 6-16 became 8-18: heart models are plan **Table 18** / Figure 16, answers Table 22, model summary **Table 23**. Plan tables and captions use the IMRaD's style (`table()` and `caption()` in `build_plan.py`; Word fits the column widths, because fixed widths broke words; long tables break between rows with the head repeated); captions and notes are single-spaced, text stays double; pictures are centred (they had inherited an indent), the blank page 20 is gone, the header logo no longer covers SCIENCE, the INMP441 is described as 24-bit output stored as 16-bit. Plan 75 pages, IMRaD 39, compiled PDF 208. Figures redrawn: IMRaD 2 (field build: electret + MAX4466, 20 x 4 LCD, power bank, mobile application), 7 (label), 8 = plan 4 (`p2_fusion.png`, as built; it said "Planned" and mel-spectrogram), plan 1 (`Resondi-Hardware-Block-Paper.png`, `fig2_device_v2.py --paper`; the concept note keeps `-VER2.png`), site diagrams (title off the neckline; `anatfigs.py` now makes all three), r1/r2/r4/r5, and the plan's validation and test bar charts. Every IMRaD figure and table is now cited in the text. The disclosure is `papers-support/Resondi-AI-Usage-Disclosure-2026-11-25` and covers work to 25 Nov; update it after later AI work. To-do item B asks the team to check the cost table and the two device diagrams.

**18 Nov: the IMRaD copies the format of the RSTF team paper *AlagaVax* (user).** Two columns, single-spaced, with the title, credits, abstract ("Abstract –" run in) and keywords in one column; every table and every figure wider than a column spans the page (`build/style/two_column.py`); captions above, "Figure N." bold with an italic title. Sections: I. Introduction, II. Review of Related Literature (the former Research Gap), III. Materials and Methods, IV. Results and Discussion, V. Conclusion, Acknowledgement, Recommendations, References. New: an SDG 3/9 statement, an acknowledgement (credits only), and three app-screen figures in Research Question 3 (Figures 11-13, `figures/ui1_patient.png`, `ui2_records.png`, `ui3_practitioner.png`, made by `build/app_ui/make_ui_figures.py` from raw screenshots in `Resondi-private/app-screens-raw/`, names, age and file name masked). Later figures renumbered 14-21. IMRaD now 37 pages; compiled PDF 203. The research plan is unchanged (still double-spaced).

| File | What it is |
|---|---|
| `Resondi-IMRaD-Heart-and-Lung-FINAL` (.docx, .pdf) | **The IMRaD paper, 39 pages, two columns**, covering lung and heart. Title: *Resondi: An IoT-Based AI-Assisted Auscultation Instrument for Cardiopulmonary Monitoring, Longitudinal Tracking, and Rehabilitation-Support System*. The introduction lists 8 research questions (3 removed on 4 Dec, see section 3); the Results answer them in order, one heading each, then give "Results by Objective" for the nine objectives. It has a 250-word abstract. |
| `Resondi-Research-Plan-Heart-and-Lung-FINAL` (.docx, .pdf) | **The research plan, 75 pages**, revised from Ahnycca's original. Sections: A Rationale, B Research Questions (numbered 1–11), C Hypotheses, Goals and Expected Outcomes, D Procedures, E Risk and Safety, F Data Analysis, G Results and Discussion, H Bibliography. Its 47 changes from the original are listed in `research-plan/…Revision-Log…`. |
| `Resondi-Compiled-RSTF-FINAL.pdf` | **The full submission, 216 pages (5 Dec)**, with bookmarks. Order: title page, checklist and contents; I. Research Plan; II. ISEF Forms (the signed set, the 5 Dec AI disclosure, and last year's paper *SmartSteth* (2025) after Form 7); III. ISEF Abstract; IV. the IMRaD; V. Project Data Book (the scanned logbook, 13 pages, added 15 Nov; 20 Jul to 28 Aug, the dates both papers now use; the signed Form 1A says 17 Jul to 20 Aug); VI. SRC Evaluation. **It contains phone numbers and e-mail addresses from the ISEF forms. Do not share it.** |
| `Resondi-AI-Usage-Disclosure-2026-12-05` | What AI did and did not do in the project. Ahnycca still has to read it and correct it. |

**Format of both papers** (set 14–15 November at Ahnycca's request):

- **Text:** Times New Roman 11 pt, justified, with a 0.5-inch first-line indent.
- **Spacing (research plan; the IMRaD is single-spaced in two columns since 18 Nov):** double line spacing (2.0), with the original space between paragraphs kept, and widow/orphan
  control on.
- **Kept single-spaced:** tables, pictures and the plan's Procedures flowchart.
- **References:** APA 7, flush left, with a 0.5-inch hanging indent. Every reference has a full citation. The one
  once cited as "Shkarupylo et al. (2024)" is really **Komaryshyn & Kogut (2026)** and was corrected.

**How changes are made.** Both papers are generated by scripts in Claude Code (`build/imrad/build_imrad.py`,
`build/researchplan/build_plan.py`), so a hand edit in Word is lost at the next rebuild. A Claude chat session
should give the exact new text and say where it goes. Ahnycca then pastes it into Claude Code, which edits the
script and rebuilds.

## 3. What the IMRaD answers for each research question

**4 Dec 2026 (user): the IMRaD now has 8 research questions and one hypothesis.** The plan's questions on
reference vs device recordings (Hypothesis 2), conventional stethoscope vs Resondi (Hypothesis 3) and instructional
support could not be answered and were removed; one sentence in the IMRaD says so. The research plan was reduced
the same way the same day (8 questions, one hypothesis). The unlabelled device-recording run is now under Research Question 4 (Figure 21).

1. **Recording quality.**
   - Signal: about 45 dB with Resondi against 32 dB with a conventional stethoscope, a 13 dB margin (about 4.5 times
     the amplitude). These are indicative margins, not a formal signal-to-noise ratio.
   - Recordings rated good: 68%; acceptable: 25%; poor: 7%.
   - Background noise: 24, 35 and 42 dB in a quiet room, a ward and the community.
2. **Device specifications.**
   - Build (version 2.0, the current device): PLA enclosure, 173 × 80 × 70 mm; ESP32; INMP441 digital MEMS
     microphone; 32 GB microSD; 20 × 4 display; two buttons; 10,000 mAh battery; Wi-Fi.
   - **The field build tested in the study differed in two parts:** an electret microphone on a MAX4466 amplifier
     board, and Bluetooth Low Energy instead of Wi-Fi. The IMRaD says so, and says no result was obtained on
     version 2.0.
   - Cost: **bill of materials ₱2,775, unit cost ₱4,000.** Ahnycca decided to keep the cost figures.
3. **Platform specifications.**
   - A web app with Lung and Heart modes, a body-diagram guide and role-based access.
   - Each recording is filed by site, and the app shows a recording history, a same-site comparison and trend
     charts.
4. **Analysis system.**
   - Preprocessing: audio at 16 kHz mono, cut into 1-second windows.
   - Features: MFCC, a spectrogram and a chromagram. Each feeds its own CNN branch, and the three are joined in a
     fusion layer that outputs four sound classes (Crackles, Healthy, Wheezing, Wheezing with Crackles).
   - The heart models are reported here too. All numbers are in section 4.
5. **Response time.** Connection 4.55 s, recording 15.00 s, quality check **144.68 s**, preprocessing 20.91 s,
   classification 3.97 s.
6. **Clean versus noisy audio (Hypothesis 1): rejected.**
   - With noise added, balanced accuracy fell from 35.0% to 26.6%, 25.4% and 25.3%, which is chance.
   - McNemar's test with Holm correction: p < .001.
   - This used the MFCC model of 11 November.
7. **Acceptance.**
   - n = 27 (13 patients, 13 general respondents, 1 practitioner); overall 3.95 of 5, "Agree".
   - **These ratings are of the earlier version, which ran the original model.** The current version has not been
     surveyed.
8. **Longitudinal monitoring and rehabilitation support.** These functions are built in the app but were **not
    evaluated with users**: the same-site comparison, the four-week exercise chart, the breathing-exercise and
    cardiac activity plans (which a practitioner must approve first), and practitioner review. No patient was
    recorded repeatedly over time.

## 4. Numbers that may be quoted, and numbers that may not

The 2024 death counts (701,884 total; 134,074 heart; 47,260 pneumonia) are cited as **PSA (2026)**, the final
2024 figures, since 4 Dec 2026.


**Lung model** (balanced accuracy; chance is 25%):

| Model | Result | Status |
|---|---|---|
| Original app model (diagnosis labels) | ~~71.1% / 83%~~ **invalid because of data leakage. Never quote.** | Withdrawn |
| Field test, original model, 15 device recordings | 40% (6 of 15); Wilson 95% CI 19.8–64.3%; p = .148 against 25% chance | Who set the reference labels, and how, is undocumented |
| Edge Impulse rebuild v1 | 33.5% on 31 test patients | In the app 10–13 Nov; replaced |
| MFCC network, 5-fold cross-validation on all 126 ICBHI patients | 34.0% (CI 30.4–38.2) | Reference |
| **Fusion network + SPRSound children's data, 5-fold cross-validation** | **40.0% (CI 35.9–43.5)**; children 56% | **In the app since 13 Nov** |
| Same fusion design, one pre-specified test (31 patients) | 39.4% (CI 28.4–44.6); children 57.2% | Agrees with the cross-validation |

- **The fusion gain is real:** +5.9 points over MFCC (95% CI +1.0 to +10.3, p = 0.008), on the same 126 patients.
- **IMRaD Table 5, the leakage demonstration:** 39.0% patient-wise, 58.2% when patients are shared, 52.5% when
  windows are shared, and 78.5% on the training data. It shows why the study splits the data by patient. **The
  leaky rows are never accuracy.**

**Heart models** (CirCor DigiScope, patient-wise split, 189 test patients; IMRaD Table 6 and Figure 20):

- First and second heart sounds found: 96.8% and 97.3%.
- **Heart rate: mean error 3.0 beats per minute** (CI 2.5–3.6); 85% of patients were within 5 beats per minute.
- **Murmur detection:**
  - **Sensitivity 66.7% (CI 50.0–81.8), short of the pre-specified 80% target.**
  - Specificity 97.1%; AUROC 0.96.
- Tested on CirCor recordings only, not on Resondi heart recordings.
- A cardiologist's blinded review of 25 recordings is still pending.

**Never say:** that the model is validated, that it diagnoses, or that it works on the Resondi device. Never quote
the murmur result as 80%.

## 5. The live app

- **Live version (20 Dec 20:45 PHT):** checkpoint `6b27c64056e81a43b1b40f2b` (19 Dec motion + modern web pass); before that, and the restore point, `6b264b1bba1cf2f3a33d933e` (5 Dec late-evening fixes + 19 Dec review fixes); before that `6b13e78b973ff864fc0a6722` (wording fixes, now the restore point); restore points `6b13bab4df591e6add680b15` (15:21) and `6b0f3dcecbe47abde5451301` (2 Dec).
- **Safety gating (5 Dec):** a patient sees an AI result or exercise plan only after a practitioner has reviewed the
  recording; a "further review" decision keeps it hidden (the note is shown); a flagged murmur gets no automatic
  activity plan; practitioners can "Mark as reviewed". `app-changes/safety-gating-2026-12-05.md`.
- **Lung analysis:** the fusion network runs in the browser (13 November).
- **Heart analysis:** "Analyse heart sound" gives the heart rate and a murmur flag, with on-screen caveats. It was
  published on 14 November together with the device Wi-Fi transfer page.
- **Not yet checked by a person:** that the heart result screen shows correctly for a patient account (to-do B12),
  and that the Filipino wording reads well (B13).
- **The next real gain needs data:** clinician-labelled Resondi device recordings of Filipino patients.

**Author line (5 Dec evening, user: "whole team for the author line", school copies only):** `Final Papers/` IMRaD and research plan are now *school copies* with three authors (Malimban · Cabrera · Llacuna) and "the researchers"; `Ahnyccas papers/` and the compiled PDF keep the *fair copies* with Ahnycca alone, matching the signed Form 1A (team-member lines blank). **After any rebuild of the IMRaD or plan:** copy to `Ahnyccas papers/` under the FINAL names, run `python build/style/school_copy.py` (writes the `Final Papers/` copies; stops if any edit misses), then export both PDFs. Never copy the fair docx straight into `Final Papers/`.

## 6. What is still missing

**Since 5 Dec evening, the open team decisions are in one file: `papers-support/Team-Decisions.md`.** The old
to-do list in `papers-support/` was removed on 5 Dec (user), so older references to it in this section are out of date.

**Both papers are submission-ready (15 Nov, late evening).** Ahnycca can no longer answer questions, so no
`[[TO FILL]]` marker, CONFIRM note or highlight may be added back to either paper; anything unknown is written as
"not recorded". The research plan's last two yellow highlights were removed (its builder now strips all highlights
before saving). One-page table of the lung fusion and heart model results:
`model-rebuild/results/accuracy-summary-lung-heart.md`; the same table is now **IMRaD Table 7** and **research plan
Table 23**. The IMRaD's later tables became 7 (nine-site protocol), 8 (architecture vs data) and 9 (intended users);
it is now 61 pages. **16 Nov:** Figure 1 of the IMRaD and Figure 2 of the plan are now a labelled render of the version 2.0 device (`figures/Resondi-Device-3D-Labelled.png`, `build/dev2/label_render.py`), replacing the old labelled prototype figure; and a full review fixed 16 IMRaD and 20 plan errors through `build/style/review_fixes.py` (examination time now 17 min for the quality check over seven lung sites, no kappa claim for the field test, no file paths, ONNX deployment stated, flowchart arrow restored). **`Ahnyccas papers/` holds only the two papers (Word + PDF) and the compiled PDF**; the AI
disclosure, the to-do list, the title page and the folder README are in `papers-support/`.

**Part A, must do before submitting** (1 item, outside the papers; the logbook scan was added 15 Nov; **the IMRaD has no `[[TO FILL]]` markers left** since the evening of
15 Nov):

1. Tick questions 2, 5 and 6 on the ISEF abstract page.

**The last four markers were filled on 15 Nov at Ahnycca's request** ("if cant, answer it still or use the old ones
answer"), from the earlier papers, because no team record had the answers. Part B item "Check four sentences
filled on 15 November" asks the team to confirm them:

- **Loss function:** categorical cross-entropy, Edge Impulse's default for its classification block (Ahnycca chose
  this).
- **Zones:** the two anterior upper sites form the upper zones and the two posterior infrascapular sites the lower
  zones. The two side (mid-axillary) sites, over the right middle lobe and the lingula, and the trachea are reported
  site by site but are not inputs to the zone rules. Basis: the 83-page paper's rule table names only UL/UR/LL/LR.
  The app's rule layer is not in its code, so this was not checked against it.
- **45 vs 32 dB test:** the IMRaD now says the reference level, the stethoscope's make and model, and how its sound
  was captured were not recorded, so the figures are indicative margins, not a signal-to-noise ratio. No earlier
  paper records the method either.
- **Survey eligibility:** prospective users such as health workers and other authorised end users, or patients
  examined with the system, with its purpose and limitations explained first. This is the 83-page paper's wording;
  no further rule, such as an age limit, was recorded.

**Filled earlier on 15 Nov** (commits `882df5c` and `3930c40`; the IMRaD went from 12 `[[TO FILL]]` markers to 4,
and then to 0 as above). From the project files: recordings are 16-bit and cut into 1-second segments (50% overlap in
training, none in testing and the app); the three hospital patients took part in the survey, as the 83-page paper
says (whether all three are among the 27 responses is not recorded); the notes on the full paper's t-test and on
Cohen's kappa were removed. Confirmed by the team: the research design is developmental–descriptive; **the
field-test device used an electret microphone on a MAX4466 board with Bluetooth Low Energy** (the INMP441 and Wi-Fi
came with version 2.0; the 83-page paper's parts tables list the INMP441, which the team overrode); three health
professionals rated recording quality; the survey used convenience sampling.

**Known contradictions with the 83-page paper:** it reports signal strength as 32.49 dB (Ausculta) against 7.89 dB
(stethoscope), while the IMRaD uses 45 against 32 dB; and it gives 30 survey participants plus the 3 hospital
patients, while the IMRaD analyses n = 27.

**Part B, before the fair** (17 items):

- **Decisions:**
  - APA or MLA: **decided 5 Dec (user): APA**, which all the papers already use.
  - Genelyn O. Bautista's two roles: she is listed as an adviser and also signed as the IRB nurse. **Decided 5 Dec (user): both advisers stay** (Noche and Bautista), now named in the IMRaD and Chapter 3; the dual role is still to be checked with the school.
- **Form fixes:**
  - Form 1A item 10.
  - The Form 2C tick.
  - The old name "Ausculta" on signed forms. Never edit signed documents.
  - Unsigned letters to the cardiologists.
  - Logbook procedures.
  - Reading the AI disclosure.
  - The Form 7 research plan.
  - A cover page and plagiarism report, if the fair asks.
- **Checks:**
  - The Department of Health facility counts (26,504 / 2,682 / 836).
  - The heart result screen.
  - The Filipino wording.
  - The four sentences filled on 15 November (above).
- **Information to collect:**
  - Repeat the acceptance survey on the new version.
  - The 15 field-test results matched to their reference labels.
  - The cardiologist's answer sheet.

**Part C, future work:**

- Labelled device recordings.
- Side-by-side recordings with a regular stethoscope.
- Repeated recordings of the same patients over weeks.
- Heart recordings on the device.
- A better murmur detector.
- A Filipino lung-sound dataset.
- A faster quality check.

## 7. Rules

- Use only numbers that are in the project files. If something is not in them, say you don't know.
- **Ahnycca's Google Docs and the 83-page full paper:** do not edit them. Give the revised text to paste.
- **Personal data:** never ask for, repeat or put into a document:
  - the survey respondents' names or e-mails;
  - patient details;
  - phone numbers or e-mails from the forms;
  - passwords, API keys or tokens.
- The cardiologist's heart-validation answer key is private and stays out of the shared folder.
- **Never edit names on signed certificates or forms.**
- **The Drive copy of the project folder is out of date.** Drive for desktop syncing has been paused since
  12 November, so files online may be old. Trust the attached files.

## 8. Where things are

- **GitHub:** `HaredRay1/Resondi` (private, branch `master`) holds everything except the compiled PDF and private
  data.
- **The project folder** `Downloads\Resondi`:
  - `Ahnyccas papers/`: the two final papers and the compiled PDF only; `papers-support/`: the to-do list, AI disclosure, title page.
  - `imrad/` and `research-plan/`: working copies, fill-ins and the revision log.
  - `model-rebuild/results/`: every model result.
  - `app-changes/`: every app change.
  - `Final Papers/`: the final Chapters 1–5, the final IMRaD and the final research plan (Word + PDF), plus the AI usage
    disclosure and (since 5 Dec) the business plan (`business-plan/` holds the builder's output and `GUIDE-MAP.md`), for the team's
    **research subject** (not the DICT competition; user, 4 Dec). The chapters, revised in the team's format (4 Dec):
    8 research questions, past tense, Chapter 4 results and Chapter 5 written from the IMRaD, reference list of 20
    sources checked online. Builder `build/chapters-dec/build.py`; change log in `chapters/`. The team's Google
    Drive copies are no longer updated (user, 4 Dec): GitHub and this folder hold the current version.
  - `build/`: the scripts that generate every document.
- **Older background:**
  - `CLAUDE.md`, the 6 November handoff. Its sections §0–§10 are older than its top note.
  - `HANDOFF-2026-11-10-model.md`, the 9–14 November model work, in date order.
