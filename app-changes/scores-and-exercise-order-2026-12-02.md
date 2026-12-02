# Sound-pattern scores drop-down and exercises in order, 2 Dec 2026

**PUBLISHED 1 Dec 2026 21:36 UTC (2 Dec, 05:36 PHT)** (user: "publish"), checkpoint `6b0f3dcecbe47abde5451301`, git `be9a23da`. Restore point before it: `6b0e9c2db3b5ab11e28a5725` (1 Dec patient redesign). The live bundle was checked for the new text after the publish. The user asked for both changes on 1–2 Dec.

## 1. Score for each sound pattern, behind a drop-down
The user asked: "bring back the classification ... where it shows the confidence scores of each sound pattern category, make it a drop down feature".
- **Patient recording page:**
  - The result card's drop-down now reads "Show the score for each sound pattern" / "Hide the scores" (Filipino included).
  - It opens the four bars: possible crackles, wheezing and crackles, wheezing, and no abnormal pattern flagged.
  - A caption under the bars reads "Model score (not accuracy)".
- **Practitioner review card:** the same drop-down was added under the lung result. Before, only the top score showed.
- **Exam summary (all sites of one exam):** the same drop-down was added under each lung site's result.
- Code: new `src/components/patient/ConfidenceDropdown.jsx`. `ResultCard.jsx` takes its labels from it, and `ClassificationBreakdown.jsx` gained the caption.

## 2. Exercises run one at a time, in order
The user wrote: "I can run all exercises simultaneously". Each exercise card used to open its own player, so all of them could run at once.
- **One player at a time.** While one is open, the other cards hide their Start button and say "Finish or close the exercise that is running first."
- **Order.** Approved exercises are labelled "Exercise 1 of 4" and so on. Each one starts only after every approved exercise before it has been completed today; until then the card says "Starts after: <name>".
- **Completed today** means an `ExerciseSession` with status completed and today's date, for this recording, matched by exercise key or name.
- **Stopping early.** Stopping early or pressing "I don't feel well" does not count as completed, so the next exercise stays locked.
- **After finishing.** A "Next: <name>" button opens the next exercise in the plan. A finished exercise shows "Done today" and offers "Do it again".
- Code: `src/pages/patient/SessionDetail.jsx`.

## Checked (preview, patient account, 375–390 px)
- All six files were read back from the editor; they matched the local copies and compiled.
- **Drop-down:** it opens and shows 36 / 29 / 28 / 7% with the caption, on the test recording (a public SPRSound file, not a real patient).
- **Locking:** before starting, one Start button showed, on exercise 1, and exercises 2 to 4 read "Starts after: Active Cycle of Breathing Technique". With exercise 1 open there were 0 Start buttons and 3 "finish or close" notes. After Close, there was 1 Start button again.
- **Checked after publishing (2 Dec):**
  - **Practitioner card, live site** (test practitioner account): "Show the score for each sound pattern" opens to the same 36 / 29 / 28 / 7% with the caption.
  - **"Next" button, preview, patient:**
    - Ran exercise 1 of the test heart plan (arm circles, 1:00) to the end; the screen read "Saved to your progress".
    - "Next: Marching on the spot" appeared under the result and opened exercise 2's ready screen.
    - After Close, exercise 2 had the only Start button.
    - This left one completed arm-circles `ExerciseSession` on the test heart recording (test data).
- **Possible follow-up:** "Next" sits below the 0–10 effort rating, so a patient can move on without rating. The rating is optional today.

Source copies: `scores-and-exercise-order-2026-12-02-src/`.
