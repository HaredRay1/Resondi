# Patient-safety gating, 5 Dec 2026

**PUBLISHED 5 Dec (user: "publish").**
- **14:24 PHT:** checkpoint `6b13adbf9fbff20da433c84c` (the gating below plus the needs-review hold) went live.
- **15:21 PHT:** checkpoint `6b13bab4df591e6add680b15` (plus the heart same-site comparison) went live. **This is the live version.**
- **Restore point:** `6b0f3dcecbe47abde5451301` (live 2 Dec to 5 Dec).
- The first checkpoint of the day, `6b1322e257bbc6268f2e9679` ("safety gating 5 Dec (not published)", git `98d894f9`), was never published on its own; the two above contain it.

The sections below were written while the change was saved but not yet published; the test and the publish are recorded in "Test and publish, 5 Dec afternoon" at the end.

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

## Needs-review hold (added 5 Dec, user decision)

**PUBLISHED 5 Dec 14:24 PHT** (user: "publish"). Checkpoint `6b13adbf9fbff20da433c84c` ("safety gating + needs-review hold 5 Dec (not published)"; the label predates the publish). It contains everything above plus this hold, and was published instead of `6b1322e257bbc6268f2e9679`; the restore point is still `6b0f3dcecbe47abde5451301`.

The user decided that a recording whose review says "Requires Further Review" must keep its result and plan hidden from the patient.

**Rule.** A recording is *on hold* when its most recent review batch contains any `needs_review` decision. The batch is the set of reviews that share the newest `reviewed_at`, or `created_date` when `reviewed_at` is missing. A later batch with no `needs_review`, from the same practitioner or another, releases the recording. The hold is decided from the review decisions, not from `submission_status`, because `submitPractitionerReview` also sets `needs_review` when a completed review mixes approved and disapproved exercises. Such a mixed review is complete and is released.

**What changed** (frontend only; no schema, access-rule or function change):
- `src/lib/reviewGate.js`
  - `REVIEWED_STATUSES` is now approved/disapproved.
  - New `latestReviewBatch`, `heldFromReviews` and `releasedIdsFrom`. The last returns the released ids as a Set, with the held ids attached as `.held`.
  - `reviewedSessionIds` now returns released ids.
  - `isReviewed` returns false for a held id. Without review records, it needs `status === "reviewed"` and an approved/disapproved status.
  - New `wasReviewed`, the old broad rule. It is used only to block new analyses and plans after any review.
  - New strings `held` and `heldNote`, in English and Filipino.
- `src/pages/patient/SessionDetail.jsx`
  - `held` is computed from this recording's reviews. The results show only when the recording was reviewed and is not held.
  - When held, a card shows "Your practitioner wants to look at this recording again before the result is shown". It also shows the comments from the latest batch ("Note from your practitioner · name", quoted, at most three) and the "if you feel unwell" line.
  - The AI result, the plan, and the review and exercise cards stay hidden. The analysis card shows the waiting panel.
  - No new analysis is offered and no cardiac plan is attached (`wasReviewed`).
- `src/pages/patient/PatientDashboard.jsx`
  - Uses `releasedIdsFrom(allReviews)`, so a held recording's summary, pattern and plan stay hidden. The summary card shows the waiting message.
- `src/pages/patient/ExamSummary.jsx`
  - A held site reads "Result after review".
  - `canRunFor` blocks new analyses on any reviewed site, including a held one (`!wasReviewed(s) && !reviewedIds.has(id) && !reviewedIds.held.has(id)`).
- The charts, the Trends page and the site comparison (`visibleAnalyses`) exclude held recordings automatically. Those files were not changed.

**Checked.**
- The four files were read back from the editor and match the local copies byte for byte.
- All four compile on the preview. The unchanged importers (AwaitingReview, HeartAnalysisCard, the trend and history charts, SiteComparisonCard, Trends) also still compile.
- The helper logic was unit-tested in Node on these cases: held; released by a later batch; mixed approved/disapproved, which is released; re-held by a later batch; and the status-only fallback.

**Not checked.**
- Nothing was clicked through.
- Suggested test: as the test practitioner, review a recording with one exercise set to "Requires Further Review" and a note. As the test patient, confirm the hold card and note appear with no result or plan. Then review it again with no needs_review and confirm the result appears.

**Wording caveats.**
- In the held state the analysis card still shows the general waiting panel, including "You will get a notification when it has been reviewed". The hold card below it explains the hold.
- The status badge still reads "Requires Further Review" (from `submission_status`). After a release by a later batch, the session's `submission_status` stays as the first review set it, because the function updates the session only on the first review.

## Heart same-site comparison (added 5 Dec)

User: "do not include unable to determine on the same site comparison heart, it seems unfinished, finish it". Saved in the editor and checkpointed as **6b13bab4df591e6add680b15** ("heart same-site comparison 5 Dec (not published)"; the label predates the publish). **PUBLISHED 5 Dec 15:21 PHT** (made at the user's request "finish it"); the live version.

- `src/components/patient/SiteComparisonCard.jsx` (the only file changed). The card read only lung `AIAnalysis`, so every heart capture read "Unable to determine". For a heart recording (`modeOf(session) === "heart"`) it now compares the two most recent heart captures of the site and reads each one's `HeartAnalysis`.
  - Released capture with an analysis: heart rate ("94 BPM", or "No regular heartbeat found" / "Walang nakitang regular na tibok") and the murmur flag, "Possible murmur" / "Posibleng murmur" (red) or "No murmur flagged" / "Walang na-flag na murmur" (grey), the short forms HeartAnalysisCard's compact view shows.
  - Released capture with no analysis: "Not analysed" / "Hindi nasuri".
  - Not released (unreviewed or on hold): the gate's "Result after review" / "Resulta pagkatapos ng pagsusuri". Released = admin (`seesAllResults`) or `isReviewed(session, reviewedSessionIds(user))`, the same rule as `visibleAnalyses`. The HeartAnalysis is not even fetched for an unreleased capture.
  - When both captures show a result, one line under the columns: "Heart rate N BPM higher/lower than the previous capture." / "Same heart rate as the previous capture." (Filipino "Mas mataas/Mas mababa nang N BPM ang heart rate kaysa sa nakaraang kuha." / "Pareho ang heart rate sa nakaraang kuha."), then "Murmur flag unchanged." / "Walang pagbabago sa murmur flag.", or "Possible murmur now flagged: a practitioner should listen to this recording." / "Na-flag na ngayon ang posibleng murmur: dapat itong pakinggan ng isang praktisyuner.", or "Murmur no longer flagged. This does not rule out a murmur." / "Hindi na na-flag ang murmur. Hindi ito nangangahulugang walang murmur." The rate sentence is left out when either rate is missing.
  - Strings are inline (English and Filipino); i18n.jsx is unchanged. Lung sites run the same code path as before (only the date sort was moved into a shared helper).

**Checked.** Editor copy equals the local file; it compiles on the preview (200, HMR wrapper). **Not checked:** no click-through (the work-browser preview tab was signed in as a practitioner, and this card is on the patient's session page). Suggested test as the test patient: open heart session 6b13a40cae739f135ccf84f5 and the 30 Nov aortic recording.

## Test and publish, 5 Dec afternoon

AI agents ran the suggested test on the preview in the work browser, as the test patient and the test practitioner. The user signed in to each account herself every time; Claude entered no credentials.

**Test data created** (public datasets only, no personal data):
- ICBHI lung recording `149_1b1_Al`, uploaded on the test patient.
- CirCor heart recording `49627_AV`, uploaded on the test patient.
- Both reviewed by the test practitioner (reviews and notes now exist on them).

**Results:**

| Check | Where | Result |
|---|---|---|
| Patient side: unreviewed result, scores, observations and plan hidden; waiting panel and "Result after review" shown | preview | **PASS** |
| Flagged murmur gets no activity plan | preview | **PASS** |
| "Mark as reviewed" | preview | **FAIL**: the preview calls the *published* backend functions, so it ran the old `submitPractitionerReview`, which has no `markReviewed` path |
| "Mark as reviewed" | live, after the 14:24 publish | **PASS** |
| Patient release: after review the patient sees the result and the practitioner's note | live | **PASS** |

**Lesson:** a redeployed backend function is not used by the preview until the app is published, so a frontend change that needs a new function path can only be tested end to end on the live app (or tested in parts before publishing).

**Needs-review hold.** Added during the test at the user's decision ("keep needs review hidden"; section above), then published with the gating at 14:24 PHT.

**Heart same-site comparison.** Finished at the user's request ("finish it"; section above) and published at 15:21 PHT.

**Screenshots.** The app figures in the papers (IMRaD Figures 13-15, Chapter 4 Figures 10-12) were retaken from the published app with the test accounts on 5 Dec; names, age, sex and file names masked; the administrator panel dropped.

## Open issues found by the agents (not fixed)
- Lung results show the label "Severity · Normal".
- The Trends page's "Improving" wording.
- On a held recording: the top card's wording, and the same-site comparison card still shown on the held page.
- The status badge reads "Approved" after "Mark as reviewed" (see "For the team to decide").
- The device transfer page still shows an old example file name with "AUSCULTA".
- The AI-written observations are worded more strongly than the screening framing.
