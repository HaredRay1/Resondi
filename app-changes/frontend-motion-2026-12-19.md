# Front-end motion and Tibok animation (19 Dec 2026): PUBLISHED 20 Dec 20:45 PHT

The user asked: "can you make it more better, front end wise. I want the stethoscope to have more movements etc, swarm with agents to improve the front end".

Four agents worked in parallel, each owning separate files. The shared brief set the design rules (unslop look kept, reduced motion respected, 375 px) and the safety rules (Tibok never reacts to a result; nothing about what is shown or hidden changes; no new claims).

- **Checkpoint:** `6b26502ad400ff287e25c16e`, then `6b266a767b8d08b06338ad18` (welcome example card wording).
- **Published** inside checkpoint `6b27c64056e81a43b1b40f2b` with the modern web pass; restore point `6b264b1bba1cf2f3a33d933e`.
- **Build:** the full production build passes (`vite build`, 115 assets). eslint reports only unused imports, most of them older.
- **Not seen on screen:** the preview needs the owner's Base44 sign-in, so the new motion has not been looked at in a browser. Look at it in the Base44 editor preview before publishing.

## A. Tibok (`src/components/brand/Tibok.jsx`, new `tibok/engine.js` and `tibok/poses.js`)

One animation clock per Tibok, with springs and no React re-render per frame. It pauses when off screen.

**Moods:**
- `idle`: bob with stretch, tubes swaying.
- `wave`.
- `happy`.
- `think`: tube taps the chin.
- `cover`: shy shimmy.
- `celebrate`: crouch, hop and squash.
- `listen`: sound arcs.
- `record` (new): pressed down, taut tubes, ripples flowing in.
- `analyze` (new): eyes scanning, dots.
- `wait` (new): breathing, glances at a "wristwatch".
- `point` (new): four directions.
- `sleep` (new): drawn z's.
- `nod` (new).

**On top of every mood:** random blinks, tubes that lag and overshoot, and a ground shadow that shrinks in the air.

**New props:**
- `follow`: the eyes follow the pointer (not on touch devices or with reduced motion).
- `interactive`: a tap or Enter gives a bounce and a floating heart, and is keyboard-accessible.
- `heartbeat`: a lub-dub pulse, for brand moments only.
- `point`: the direction for the `point` mood.

`TibokSays` forwards the new props. With reduced motion, each mood shows one still pose.

## B. Patient screens

- **SiteRecorder:** Tibok points before a file is chosen, listens once one is chosen, and shows `record` while saving.
- **FullExam and HeartExam:** a progress bar that springs forward, and each site's content slides in. A celebrating Tibok appears on "exam complete", the user's own action.
- **InferenceLoader:** Tibok `analyze`, with check marks popping in and the running step marked.
- **AwaitingReview:** Tibok `wait`, neutral even when a result is held.
- **Dashboard:** a greeter Tibok in the header that waves, then idles, and responds to taps.
- **ExercisePlayer:** a celebrating Tibok on session complete, with countdown and cue motion.
- **AuscultationGuide:** site details slide in.
- **Left alone on purpose:** no Tibok next to any result, flag, murmur output or AI summary. `ResultCard` is untouched.

## C. Welcome, sign-in, app shell

- **Welcome:**
  - Tibok is bigger, drops in, waves, follows the pointer, responds to taps and has the heartbeat.
  - The headline and buttons rise in a stagger.
  - The radial gradient and the endless shine and float loops were removed.
  - The example card no longer says "Pattern: Healthy". After a first change to "AI flag: No crackle or wheeze", the user chose **"Status: Sent for review"** (Filipino "Ipinadala para suriin"), so the card shows no AI result at all (checkpoint `6b266a767b8d08b06338ad18`).
- **Login and Register:**
  - Tibok nods when an email or password becomes valid, follows the pointer, and keeps covering its eyes during the password.
  - Register's step slide direction was fixed.
  - Errors wiggle.
  - The confetti heart is now an SVG.
- **App shell:**
  - The active nav pill slides (sidebar and bottom bar), and items give press feedback.
  - Page content fades and rises on route change, done inside AppShell with no remounting.
  - The bell swings once when new notifications arrive.
  - The theme toggle morphs.
  - The loading screen and PageLoader show Tibok `listen`.
  - EmptyState shows Tibok `think`, interactive.
- **Unchanged:** all auth, routes, guards and the admin flow.

## D. Practitioner and admin

- Stat numbers count up.
- Case and patient rows stagger in on first load only.
- A check mark draws in after the practitioner's own review action (`SessionReviewCard` has a new `justReviewed` prop).
- The AudioPlayer has a smoother playhead and icon swap.
- The pending page shows Tibok `wait`.
- Admin verify and reject rows fold away.
- The profile avatar's gradient was removed.
- **Unchanged:** review and verification logic, and all wording.

## Open

- Hard-coded English or bilingual strings that were already there (Welcome copy, ThemeToggle labels, ForgotPassword and ResetPassword) are still not in i18n.
- Older unused imports remain in `SessionDetail.jsx` (`trHistory`) and `PractitionerPatientDetail.jsx`.
