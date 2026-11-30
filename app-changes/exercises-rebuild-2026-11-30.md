# Exercise rebuild, 30 Nov 2026 (PUBLISHED 30 Nov 22:31 UTC = 1 Dec 06:31 PHT)

Published as checkpoint `6b0df94b7eef7c0e6261134c`, together with the practitioner triage dashboard (below).

Restore point before the change: `6b0d83fa15492bb7c6c2254d`. The live app is still checkpoint `6b0ae8bf2f74aad6b72e82be`.

## What changed
- **One exercise library** (`src/lib/exerciseLibrary.js`): 12 exercises, each with its own timed program, dose, steps, effort guide, stop signs and checked sources.
  - Breathing: pursed-lip, diaphragmatic, active cycle of breathing (ACBT), huff coughing, chest expansion.
  - Warm-ups: shoulder rolls, arm circles.
  - Cardio: marching on the spot, easy walking, brisk walking intervals, light jogging in place (3 × 40 s), walk-jog intervals (NHS Couch to 5K week 1: 5 min walk, 7 × 60 s jog / 90 s walk, 5 min walk).
  - Before, every exercise, jogging included, ran as an inhale/hold/exhale timer.
- **Plan rules** (`planFor`), written into each exercise's "why" so the practitioner sees them:
  - Heart: no analysis → light activity only; murmur flagged → light only (ACSM screening lists a murmur as a reason for medical clearance); rate outside the usual resting range for age, or not measured → light only; otherwise warm-up, marching, jogging intervals and walk-jog. Age 65+ gets brisk walking instead of jogging.
  - An unreviewed heart plan is rebuilt when the heart analysis is run. A reviewed plan is never changed. This settles to-do #9 (jogging suggested before review), pending the team's agreement.
  - Lung: by classification as before, plus age, and a "severe" rating keeps the plan to breathing techniques.
- **Session player** (`ExercisePlayer.jsx`):
  - a readiness check before starting (chest pain, dizziness, fever, breathless at rest);
  - voice and tone cues ("Jog gently for 60 seconds"), an interval timeline, pause and resume;
  - an "I don't feel well" stop with 911 advice (nothing saved, so no nagging);
  - a 0–10 effort rating saved afterwards;
  - the screen stays awake, and the timing stays correct with the tab in the background.
- **Animated figure** (`ExerciseFigure.jsx`): a jointed body that walks, jogs (with a flight phase), marches, circles its arms, rolls its shoulders, and breathes (belly or lungs fill; air at the nose, pursed lips or a huff).
- **Practitioner review card:** each exercise shows a demonstration, the exact program, the total time and why it was chosen.
- **Plans saved before 30 Nov** keep the names and lengths a practitioner approved (Seated Marching 2 min, Gentle Walking 5 min).
- **Data:**
  - `AIRecommendation.exercises[]` gains `key` and `why`; `ExerciseSession` gains `exercise_key` and `effort_rating` (live at once, additive).
  - `submitPractitionerReview` now merges the reviewed statuses into the saved exercises, so `key` and `why` survive a review (live at once).

## Sources (checked 30 Nov by a research agent)
WHO 2020 (Bull et al.), NHS Couch to 5K, CDC intensity page, ATS/ERS 2013, BTS 2013, BTS/ACPRC 2009, StatPearls pursed-lip, Cleveland Clinic (diaphragmatic, huff, box breathing), Hull and Cambridge NHS ACBT leaflets, American Lung Association, ATS 2013 EIB guideline, AHA activity recommendations and warning signs, NHS warm-up and walking pages, Newcastle NHS leaflet, ACSM screening (Riebe 2015 via Whitfield 2017).

Corrected on the way:
- four dead links;
- Couch to 5K week 1 is 7 rounds, not 8;
- the CDC puts "moderate" at 5–6 out of 10;
- the diaphragmatic-breathing caution comes from BTS 2009, not ATS/ERS.

## Tested on the preview (test patient account, 30 Nov)
- **Old approved lung plan:** cards and names correct; the marching session ran to the end and saved (key, 120 s, effort 4).
- **Chest expansion:** arms open and the lungs fill in time with the cues.
- **Controls:** pause, resume and "I don't feel well" all work.
- **New heart recording** (public CirCor 85192 aortic, a test file):
  - before analysis: light plan;
  - after analysis (88 BPM, no murmur): the plan switched automatically to the full plan with jogging.

- **Practitioner side** (Test Practitioner in the work browser):
  - The review card shows a demo, the program, the total time and the reason for each exercise.
  - All four exercises were approved with a plan note.
  - The patient then saw them approved and the jogging session ran: warm-up march, then "Next: Jog 0:40", with the jog rounds on the timeline.
- **Bug found and fixed:** the review dropped `key` and `why`, because the saved `submitPractitionerReview` had not been redeployed. Saving a function file does not deploy it.
  - Redeployed with `coding/redeploy-function`.
  - The test record's `key` and `why` were restored by hand.
  - The published app keeps the old function until the next publish.

Not yet tested: the Filipino text.

## Known limits
- Exercise guidance text (steps, why) is English only; names, doses, cues, effort and safety text are bilingual.
- The heart-rate ranges are a screening rule, not a diagnosis.
- Test data added: one heart recording (aortic, 30 Nov) on the test patient account.

## Practitioner triage dashboard (added before publishing)
- **Waiting cases are a triage queue:** initials, Lung or Heart with the site, and the screening flag (red for a possible murmur; amber for possible crackles or wheeze; grey for "nothing flagged" or "not analysed"), plus how long the case has waited. Flagged cases come first, then the longest waits.
- **Stat tiles:** waiting, longest wait, my patients.
- **Patient rows:** initials, age and sex, "N recordings · last <date>" (it said "N history").
- **Files:** `src/components/practitioner/CaseRow.jsx` (new), `PractitionerDashboard.jsx`, `PractitionerPatients.jsx`. Copies are in `exercises-rebuild-2026-11-30-src/`.
- **Checked on the live site** in the work browser. The queue rows have not yet been seen with a waiting case.
