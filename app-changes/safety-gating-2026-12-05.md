# Patient-safety gating, 5 Dec 2026

**SAVED, NOT PUBLISHED.** Checkpoint `6b1322e257bbc6268f2e9679` ("safety gating 5 Dec (not published)", git `98d894f9`). Restore point: `6b0f3dcecbe47abde5451301`, the live version since 2 Dec (the app had no changes since that checkpoint, so no new restore point was needed). The live app is unchanged until someone publishes.

The user asked on 5 Dec: "for the app safety, change the app". A clinical reviewer of the team's papers found two risks:
1. Patients saw each AI result (lung pattern and its score drop-down; heart rate and murmur flag) as soon as it was computed, before any practitioner review. The lung model is about 40% balanced accuracy and misses most wheezes; the murmur model misses about one murmur in three. An unreviewed "no abnormal pattern" or "no murmur" can falsely reassure.
2. Heart recordings auto-suggested an activity plan (for example light jogging) before review, including a light plan when a murmur was flagged. An undiagnosed murmur such as aortic stenosis can make exertion unsafe. This was open item #9 in `end-to-end-test-2026-11-28.md`.

## What changed

### 1. Results only after review
"Reviewed" means a `PractitionerReview` exists for the recording (only the `submitPractitionerReview` function can write one), or the session carries the status that function sets (`status: reviewed`, or `submission_status` approved / disapproved / needs_review). The rule lives in `src/lib/reviewGate.js`.

**Patient, before review:**
- **Recording page:** the audio, site, date and symptoms stay visible.
  - Lung recordings: the patient still runs the analysis, which is saved for the practitioner. In place of the pattern, scores and observations, a panel reads "Recording saved. Your result will be shown after a practitioner reviews this recording", followed by "Send it to a practitioner below" (or, once sent, "It has been sent for review. You will get a notification...") and "If you feel unwell, do not wait for the result: contact a health worker."
  - Heart recordings: the same panel replaces the heart rate and murmur flag.
  - The exercise section reads "Exercises are suggested only after a practitioner reviews this recording."
- **Exam summary:** each site shows "Result after review", with one explanatory line at the top.
- **Dashboard:**
  - The summary card shows the waiting message.
  - The "last recording" card no longer shows the pattern.
  - The plan card uses only reviewed recordings.
- **Charts:** the trend card, sound history, progress chart, Trends page scores and the same-site comparison count only reviewed results. An unreviewed capture in the comparison reads "Result after review".

**Patient, after review:** everything shows as before, plus the practitioner's note even when there was no exercise plan.

**No new analysis after a review.** Once a recording has been reviewed, a lung or heart analysis is no longer offered on it, so no unreviewed result can appear on a reviewed recording. In that case the page reads "This recording was reviewed without an automated analysis." A cardiac plan is also never attached after review.

**Practitioners and admins** (`role` or `app_role` admin) see everything as before.

All new text is in English and Filipino, inline: `GATE_TEXT` in `reviewGate.js`, plus the strings in `SessionReviewCard.jsx`. The i18n file was not touched.

### 2. No activity plan from an unreviewed recording; none at all for a flagged murmur
- **Unreviewed plans are hidden.** Lung and heart plans are still generated for the practitioner to review, but the patient does not see them (names, reasons or "why" text) until the review.
- **No automatic plan for a flagged murmur.** `heartPlan()` in `src/lib/exerciseSessions.js` now returns no exercises, with the reason "no activity plan is suggested automatically: the practitioner who listens to the recording decides what activity is safe". It used to return a light plan of breathing, gentle walk and arm circles. `heartPlan()` overrides the murmur branch of `planFor()` in `exerciseLibrary.js`, which was left unedited because the file is too large to rewrite safely through the API; every heart plan goes through `heartPlan()`.
- **The plan is marked.** A plan with no exercises is saved with `no_plan: true`, a new additive boolean on `AIRecommendation`. The schema change is live at once; access rules are unchanged. `parseExercises` returns no exercises for such a plan; before, it split the recommendation text into fake exercises. Lung "undetermined" results now get `no_plan` too.
- **"Mark as reviewed" for practitioners.** When a recording has nothing to decide (no exercises, or no plan record at all, as with exam lung sites analysed from the exam summary), the review card says so, asks for the activity advice in the plan note, and offers **Mark as reviewed**. This calls `submitPractitionerReview` with `markReviewed: true`. The function writes one review (decision approved, `exercise_index` -1) carrying the note and marks the case reviewed, which releases the result to the patient. Without this path, those cases could never be reviewed.

## Files
Copies are in `safety-gating-2026-12-05/`.
- New: `src/lib/reviewGate.js`, `src/components/patient/AwaitingReview.jsx`
- Patient: `src/pages/patient/SessionDetail.jsx`, `ExamSummary.jsx`, `PatientDashboard.jsx`, `Trends.jsx`; `src/components/patient/HeartAnalysisCard.jsx` (new `hideResult` and `sent` props), `SiteComparisonCard.jsx`, `LongitudinalTrendCard.jsx`, `SoundHistoryChart.jsx`, `ProgressTrendChart.jsx`
- Plans: `src/lib/exerciseSessions.js` (`heartPlan`), `src/lib/exercises.js` (`no_plan`)
- Practitioner: `src/components/practitioner/SessionReviewCard.jsx`, `src/pages/practitioner/PractitionerPatientDetail.jsx`
- Backend: `base44/functions/submitPractitionerReview/entry.ts`. It was saved and redeployed with `coding/redeploy-function`. The change is additive: requests without `markReviewed` behave exactly as before. Base44's docs say the published app keeps the previous function version until the next publish.
- Schema: `base44/entities/AIRecommendation.jsonc` (`no_plan` added; access rules unchanged)
- Not changed: entity access rules, `exerciseLibrary.js`, i18n, the PDF export (it already lists only approved recordings).

## Checked
- All 15 frontend files were read back from the editor and matched the local copies byte for byte. All compiled on the preview: `exercises.js` has no imports, so the check script marks it COMPILE-FAIL by mistake, but it returned 200 and was transformed.
- The schema was read back and has `no_plan`, with the same access rules.
- `code/search` shows the new function source in the editor. The redeploy call returned without error. The deployed code could not be read back, because the list endpoint is too large.
- The checkpoint preview build is ready, with no build error, and is not deployed.

## Not checked
- **Nothing was clicked through.** The work browser (9334) was not running, so no screen was tried signed in as the patient or the practitioner.
- **"Mark as reviewed" has not been run end to end** with the test practitioner.

Suggested test on the preview:
1. As the test patient: open the existing test heart recording and a lung recording, and confirm the waiting panel appears on any that are unreviewed.
2. Record a new one and run its analysis; confirm the result is hidden and the plan section shows the waiting line.
3. Send it to "Test Practitioner (not real)" and review it, or mark it reviewed; confirm the result and plan then appear for the patient.

Running the analysis on a new recording creates test data.

## For the team to decide
- **Status badge wording.** After "Mark as reviewed" the badge reads "Approved". It means the review is complete, not that the result is normal. A "Reviewed" status would need an i18n change, through a builder turn.
- **Activity advice is free text.** A practitioner can only give it in the plan note: there is no way to add exercises from the library during review. Building that is a larger feature.
- **Exam summary lung sites get no exercise plan.** Their analyses never created one (this predates the change); they can now be marked reviewed.
- **Reviewed case with no session id.** A practitioner review with no `session_id` (none expected; the function always sets it) still counts through the session status.

## How to publish
Only on the user's explicit "publish": `POST /api/apps/6a927c5e8ee8ac619e690f90/deploy` with `checkpoint_id: 6b1322e257bbc6268f2e9679`. Double-check the id first. Alternatively, publish from the Base44 editor. After publishing, check that the live bundle contains "Result after review".

## How to roll back
Restore checkpoint `6b0f3dcecbe47abde5451301` in the editor, or deploy it.
- The `no_plan` field is harmless to the old code; leave it.
- The redeployed function accepts the old frontend's requests unchanged, so the function needs no rollback. To be exact, redeploy the 2 Dec source from that checkpoint.
