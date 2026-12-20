---
tags: [app]
---
# App (Base44, resondi.base44.app)

**What it does:** Lung and Heart modes with guided chest diagrams; files each recording by site; runs the lung
fusion network and the heart models in the browser; recording history, same-site comparison, trend charts;
practitioner review (confirm, change, repeat); English and Filipino; light and dark mode.

## Change records
- [[unslop-redesign-2026-11-27]]: redesign (Nunito, quiet colours, real waveform)
- [[welcome-and-security-2026-11-28]]: Maya-style welcome page, camera guide prototype, security check
- [[tibok-and-signup-2026-11-28]]: Tibok the mascot, step-by-step sign-up, new sign-in
- [[end-to-end-test-2026-11-28]]: test as patient, practitioner and admin; 14 fixes
- [[exercises-rebuild-2026-11-30]]: exercises rebuilt with timed programs, animated figure and safety rules; practitioner triage dashboard (published 30 Nov 22:31 UTC)
- [[safety-gating-2026-12-05]]: results and plans only after practitioner review, needs-review hold, Mark as reviewed, heart same-site comparison (published 5 Dec 14:24 and 15:21 PHT)
- [[fusion-model-v2-and-device-transfer]] · [[heart-models-v1]] · [[seven-sites]] · [[model-4-class-labels]]

## Restore points (Base44 checkpoints)
| When | Checkpoint | State |
|---|---|---|
| 27 Nov | `6b0986f012fe3b837ac6627f` | before the unslop redesign |
| 28 Nov | `6b0a928421c712d4439e42b2` | before the Maya-style welcome page |
| 28 Nov | `6b0a999badd28a49c8f03865` | before the camera guide |
| 28 Nov 09:22 UTC | `6b0a9d56ed95d5e40911124a` | welcome + camera guide (published) |
| 28 Nov 10:43 UTC | `6b0ab05ce9546a130c909430` | Tibok + sign-up (published) |
| 28 Nov 10:56 UTC | `6b0ab34d0feca7058636b40e` | dark mode (published) |
| 28 Nov | `6b0ab5a2b5fb58e2a2b9fe56` | security limits + lockout message (before the test fixes) |
| 28 Nov 14:44 UTC | `6b0ae8bf2f74aad6b72e82be` | end-to-end test fixes + lockout message (published) |
| 30 Nov | `6b0d83fa15492bb7c6c2254d` | before the exercise rebuild |
| 30 Nov 22:31 UTC | `6b0df94b7eef7c0e6261134c` | exercise rebuild + practitioner triage dashboard (published) |
| 1 Dec 10:06 UTC | `6b0e9c2db3b5ab11e28a5725` | patient redesign: Today dashboard, plan card, history filter (published) |
| 2 Dec 05:36 PHT | `6b0f3dcecbe47abde5451301` | sound-pattern score drop-down + exercises in order ([[scores-and-exercise-order-2026-12-02]]) (published; restore point for 5 Dec) |
| 5 Dec | `6b1322e257bbc6268f2e9679` | safety gating: results and plans shown to patients only after practitioner review; no automatic plan for a flagged murmur; Mark as reviewed (saved; never published on its own, contained in the next two) |
| 5 Dec 14:24 PHT | `6b13adbf9fbff20da433c84c` | safety gating + needs-review hold: a recording whose latest review asks for further review stays hidden from the patient, the practitioner's note shown ([[safety-gating-2026-12-05]]) (published; restore `6b0f3dce`) |
| 5 Dec 15:21 PHT | `6b13bab4df591e6add680b15` | + heart same-site comparison (heart rate + murmur flag; "Result after review" before review) (published; restore `6b0f3dce`) |
| 5 Dec 18:29 PHT | `6b13e78b973ff864fc0a6722` | + wording fixes: "AI flag" label instead of "Severity", Trends "Score change · Higher score", "AI notes on this recording" and screening-language prompt, no AUSCULTA example file name (published; restore `6b13bab4`; [[app-fixes-2026-12-05]]) |
| 19 Dec 17:15 PHT | `6b264b1bba1cf2f3a33d933e` | + the 5 Dec late-evening fixes (Reviewed badge, held page, device note, transfer button, History PDF, notification title) + 19 Dec review fixes: page stops sending patient history; build fix in DeviceTransfer. Backend (live on save): severity without an AI language model, admin allowlist; demo practitioners pending (published; the restore point; restore `6b13e78b`; [[review-fixes-2026-12-19]]) |
| 20 Dec 20:45 PHT | `6b27c64056e81a43b1b40f2b` | + 19 Dec motion (Tibok engine, "Sent for review" example card) + modern web pass: contrast, text size, page titles, labels, lighter History (published, **current**; restore `6b264b1b`) |

## Open
- [x] Security limits live 28 Nov: 5 admin password tries per 15 min; 40 AI calls per user per hour
- [x] Lockout message published 28 Nov 14:44 UTC
- [ ] Decide: delete the test data from the end-to-end test? ([[end-to-end-test-2026-11-28]])
- [ ] Try the camera guide on a phone; it was never checked against physician-marked sites
- [ ] A Filipino speaker reads the new Filipino text
- [x] IMRaD app figures 13-15 (and Chapter 4 Figures 10-12) retaken from the published app, 5 Dec
- [ ] Open from the 5 Dec test: "Severity · Normal" label on lung results; Trends "Improving" wording; held recording's top card and comparison card; "Approved" badge after Mark as reviewed; old "AUSCULTA" example file name on the transfer page; AI observations worded too strongly ([[safety-gating-2026-12-05]])
- [ ] Decide: delete the 5 Dec test data (ICBHI 149_1b1_Al and CirCor 49627_AV on the test patient)?
- [x] Publish the exercise rebuild and the triage dashboard (30 Nov 22:31 UTC)
- [ ] Team agrees the jogging rule for heart plans (#9); since 5 Dec a flagged murmur gets no automatic plan

Editing without credits: write files through Base44's API; only builder chat turns cost credits.
Saving a backend function file does **not** deploy it: redeploy it (`coding/redeploy-function`).
The preview calls the **published** backend functions: a new function path (e.g. Mark as reviewed, 5 Dec) works only after the app is published.
Testing: Claude uses the [[Work browser]] only, with a new tab per role account.
