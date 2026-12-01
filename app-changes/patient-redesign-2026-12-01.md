# Patient screens redesign, 1 Dec 2026

**PUBLISHED 1 Dec 2026 10:06 UTC** (user: "publish"), checkpoint `6b0e9c2db3b5ab11e28a5725`, git `9e09c662`. Restore point before it: `6b0df94b7eef7c0e6261134c` (the 30 Nov exercise rebuild). The live bundle was checked for the new text after the publish.

## Dashboard (`src/pages/patient/PatientDashboard.jsx`)
- The title is "Today" with the date.
- **"Your exercises" card first** (new `src/components/patient/PlanCard.jsx`):
  - the approved exercises with small animated figures and minutes;
  - a 7-day strip that fills on days with a completed session;
  - sessions and minutes this week;
  - how many plans are waiting for review;
  - the practitioner's note.
  - It uses the newest recording whose plan has an approved exercise, otherwise the latest plan.
- **Two compact record buttons:** Record lungs (7 sites) and Record heart (5 sites), each with a link to its placement guide.
- **Removed:**
  - the old Recommendations card, which showed "Pending Review" on a plan that was already approved;
  - the fake waveform.
- The empty lung-status card now shows only when there are no recordings.

## History (`src/pages/patient/RecordingHistory.jsx`)
- All / Lung / Heart filter with counts.
- Recordings are grouped under Today, Yesterday or the date.
- Each row reads "Heart · 10:40 PM · 20s".
- Export as PDF is a small button on the right instead of full width.
- Filipino labels are included.

## Checked
- On the preview at 390 px wide, as the patient, before publishing. Nothing scrolls sideways.
- All three files were read back from the editor and matched the local copies, and they compiled.

Source copies: `patient-redesign-2026-12-01-src/`.

## Still open
- The Trends page: three mostly empty charts at the bottom of the dashboard belong there.
- The recording page is very long.
- The profile page has not been reviewed.
