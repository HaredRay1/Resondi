# App fixes after the expert review (19 Dec 2026)

Source: `papers-support/Resondi-Expert-Review-2026-12-19.md`, findings A1 and A7. These edits were made through the Base44 code API, not the builder, and used no credits. Checkpoint **`6b264743af531426ca9f7d59`**. Then a build fix in `DeviceTransfer.jsx` (checkpoint `6b264b1bba1cf2f3a33d933e`), **published 19 Dec 2026 17:15 PHT** with the 5 Dec fixes. Restore point `6b13e78b973ff864fc0a6722`.

| Change | Where | Live? |
|---|---|---|
| **The severity function no longer uses an AI language model or any patient data.** Until today `assessSeverity` sent the patient's age, sex, symptoms, medical history and family history to Base44's `InvokeLLM`, which set the flag level and wrote the patient's note. It now returns the same rule as `deriveSeverity()` (normal → normal; undetermined → mild; otherwise moderate if the score is 85% or more, else mild), with a fixed-text note in English or Filipino. Any patient fields sent are ignored. No other function calls a language model. | `base44/functions/assessSeverity/entry.ts` | **Yes.** Backend functions go live on save. The live deploy could not be read back through the API (the response was truncated), so a live AI analysis should be run once to confirm the new wording appears. |
| **The patient page stops sending history to that function.** It now sends only the classification, the score and the language. | `src/pages/patient/SessionDetail.jsx` | **Yes, published 19 Dec 17:15 PHT** (checkpoint `6b264b1b…`). The live bundle `SessionDetail-DDYIus7X.js` was checked: it sends only classification, confidence and language. |
| **Admin can no longer be gained with the shared password alone.** `verifyAdminAccess` now grants the role only to user IDs listed in a new secret, `ADMIN_USER_IDS` (comma-separated), with the password as a second check. The secret is not set, so nobody new can become admin; the five existing admin accounts keep the role. To allow someone, set the secret in Base44 (Settings → Secrets). | `base44/functions/verifyAdminAccess/entry.ts` | **Yes** (backend function). |
| **The two demo practitioners are set to pending.** "Test Practitioner (not real)" and "Dr. Ilaya Fictis" were set from verified to pending, with a review note, so patients can no longer choose them. This reverses the 5 Dec choice to keep them. An admin can verify either again for a supervised demonstration. | `PractitionerProfile` records `6b0ad331…`, `6ad8c60b…` | **Yes** (database). No verified practitioner remains, so patients currently cannot send a recording to anyone. |

## Not changed, and why

- **Holding results from the patient on the server.** The classifier runs in the patient's own browser, so the patient's device has the result the moment it is computed, whatever the database rules say. Real withholding needs inference on the server (a backend function) and read rules tied to a server-set `released` flag. That is a larger change: it needs testing on a branch, because changed entity rules go live at once. Until then the papers should say "the interface withholds…" rather than "row-level security enforces…".
- **Patients can still edit `status` and `submission_status` on their own sessions, and their own analyses.** Tightening this changes the `AuscultationSession`, `AIAnalysis` and `HeartAnalysis` rules, which the patient pages rely on. It belongs to the same server-side redesign and should be tested first.

## Restore

To undo the function changes, restore checkpoint `6b13e78b973ff864fc0a6722` or earlier. The previous `assessSeverity` is in `app-changes/app-fixes-2026-12-05/base44/functions/assessSeverity/entry.ts`. To undo the practitioner change, set `verification_status` back to `verified` on the two records.
