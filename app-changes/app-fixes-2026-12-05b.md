# Remaining app issues, 5 December 2026 (late evening)

**State: PUBLISHED 19 Dec 2026, 17:15 PHT** (user: "publish"), checkpoint `6b264b1bba1cf2f3a33d933e`, together with the 19 Dec review fixes (`review-fixes-2026-12-19.md`). The restore point is `6b13e78b973ff864fc0a6722`. The first deploy attempt failed to build: Tailwind read the regex in `DeviceTransfer.jsx` (`storedFile`) as a CSS class, so the regex was rewritten without brackets.

The user asked (5 Dec): "for the app part, do it. keep recordings. fix alll remaining app isues". The items come from the screenshot agent's report of 5 Dec and `papers-support/Team-Decisions.md` section B. Every changed file is in `app-fixes-2026-12-05b/`. Each file was saved through the code API, then downloaded from the preview server and compared with the local copy line by line: **all 16 are identical, and all compile**.

| Issue | Fix | Files |
|---|---|---|
| "Approved" badge after "Mark as reviewed" | A recording's own status "approved" now reads **"Reviewed"** (EN "Reviewed", FIL "Nasuri na"). Badges on single exercises keep "Approved"/"Disapproved", because those are real decisions. The same change applies to the practitioner's group heading, the PDF status line, the no-plan review card, and the patient's notification ("Your practitioner reviewed your recording"). The stored status values are unchanged. | `StatusBadge.jsx` (`decision` prop), `ReviewCard.jsx` (`reviewed` prop), `SessionDetail.jsx`, `SessionReviewCard.jsx`, `PractitionerPatientDetail.jsx`, `ExportPdfButton.jsx`, `NotificationBell.jsx` |
| Held recording: the top card said "sent for review, you will get a notification" | The top card now says **"Result on hold"** and "Your practitioner wants to look at this recording again before the result is shown". The card below shows only the practitioner's note. This applies to lung and heart recordings. | `AwaitingReview.jsx` (`held` prop), `reviewGate.js` (`heldTitle`), `SessionDetail.jsx` |
| Held recording: the same-site comparison card appeared | Hidden on a held recording. | `SessionDetail.jsx` |
| Note signed with a username ("remiray068") | The patient pages show the name the admin verified, looked up from the practitioner's profile. New reviews have used that name since 28 Nov; this fixes the older ones. | `SessionDetail.jsx` |
| Full Exam banner said to import from the memory card, beside the Wi-Fi transfer page | The device note now names "Transfer from Resondi device" first, and the memory card as the alternative (EN/FIL). It is matched in `Disclaimer.jsx`, because `i18n.jsx` is too large to save through the API. | `Disclaimer.jsx` |
| Transfer button overflowed at 375 px | The step's content column can shrink (`min-w-0`), and both buttons wrap their text. | `DeviceTransfer.jsx` |
| Device file names carry the old project name | The copy stored in the app is renamed `resondi-<site>-<time>.wav`. The device firmware is unchanged (its source is not on this computer). | `DeviceTransfer.jsx` |
| "0s" duration | The duration is shown only when it is known (practitioner card and comparison card). | `SessionReviewCard.jsx`, `SiteComparisonCard.jsx` |
| "Assessing severity with AI..." loading step | Now "Writing the AI flag and notes..." (EN/FIL). | `InferenceLoader.jsx` |
| Plan reason "because the severity was rated high" (saved in plans) | Shown as "because the AI flag was high"; old saved plans are corrected where they are displayed. | `screeningFlag.js` (`cleanReason`), `SessionDetail.jsx`, `SessionReviewCard.jsx` |
| PDF "Severity" label | It does not exist: `pdf.severity` is in `i18n.jsx` but the PDF never prints it. | none |
| Same-site comparison tier (team decision 7) | The app's plan page listed it under **Pro**, although every patient already gets it. It is now listed under **Essential** (user decision of 2 Nov, confirmed 5 Dec). Prices and the payment catalog are unchanged. The business plan still says Clinical. | `subscriptionPlans.js` |
| **Found while fixing:** the History page's PDF could export a result on hold | The History page's PDF button now follows the review rules (reviewed and not on hold), and the PDF lists only approved exercises (it listed disapproved ones too). | `RecordingHistory.jsx`, `ExportPdfButton.jsx` |
| Test recordings | Kept (user: "keep recordings"). | none |

## Checked on the preview (practitioner account)

The patient record shows "Reviewed" for the recordings and as the group heading. Exercise decisions still show "Approved". "AI flag: No abnormal sound flagged" appears, and there is no "0s" and no "Severity". The patient pages need a patient sign-in, so they are checked on live after publishing.

## Who appears in "Send to another practitioner" (data change, live at once)

The list shows every **verified** practitioner account, which is how a patient chooses a practitioner. All eight verified accounts were test or demo accounts, one of them under the CEO's real name, and three were throwaway usernames. The user chose to keep the two demo accounts. On 5 Dec the other six (Serval, Raoaoao Kok, mekeyoh632, the CEO's own practitioner account, pejay36069, jenitay511) were set from "verified" to **"pending"**, with a review note. Their accounts and past reviews are kept, and an admin can verify any of them again. Still verified: "Test Practitioner (not real)" and "Dr. Ilaya Fictis" (demonstration). This change is in the database, so it is live already; it is not part of a publish.
