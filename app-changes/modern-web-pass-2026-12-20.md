# Modern web pass with Google's guidance (20 Dec 2026): PUBLISHED 20 Dec 20:45 PHT

The user asked: "install the skill/library by google 'modern-web-guidance' and apply it to the base44 resondi website".

- **Checkpoint:** `6b27c64056e81a43b1b40f2b`. Published on the user's word ("publish"), together with the 19 Dec motion work and the "Sent for review" Welcome card, which it contains.
- **Restore point:** `6b264b1bba1cf2f3a33d933e` (19 Dec).
- **Live check:** the stylesheet matches the tested build by name, the new logo and the 24 kB History file are served, and `/welcome`, `/login` and `/register` open with their new titles, no script errors and no failed requests. Signed-in screens were not opened on the live site.
- **Skill:** github.com/GoogleChrome/modern-web-guidance, commit `f86bda736bdb`, npm 1.0.5, in `~/.claude/skills/modern-web-guidance`. The npm package was compared with GitHub first (same guides, plus the search tool). It sends anonymous usage data to Google unless told not to, so that is switched off in `~/.mwgrc`.
- **Not changed:** the brand pink, the layout, Tibok, any wording about results, what is shown or hidden, sign-in calls, data and backend functions.

## What changed

**Reading**
- Grey helper text, pink link text, red and green are darker, so they reach 4.5:1 (`--brand-muted-foreground`, new `--brand-link`, `--brand-destructive`, `--brand-success`). `--brand-primary` stays `#E91E76` for fills.
- Dark mode: white text no longer sits on light pink, green or coral buttons (it was 2.6:1 on hover).
- Small text on phones is 12 px or more (it went down to 10.5 px). The bottom tabs, chart numbers and bell count are 11 px.
- Text now follows the reader's own browser text size. The page used fixed pixel sizes before.

**Speed**
- The History screen no longer loads the PDF maker until someone asks for a PDF: its own code went from 422 kB to 24 kB. A failed download now shows a message.
- One font request instead of three. Baloo 2, which nothing used, is gone.
- The logo is a 17 kB WebP instead of a 203 kB PNG (the PNG is kept).
- Dark mode is set before the first paint (`index.html`; keep it in step with `src/lib/theme.js`).

**Keyboard and screen readers**
- Every screen has its own title, and the change is spoken (`src/components/RouteAnnouncer.jsx`). Titles never name a person.
- Skip link, main landmarks, named menus, heading levels without gaps.
- Form fields have real labels; sign-in errors are tied to the fields; Escape closes the notification panel.
- Windows high-contrast mode shows a focus ring.

**Phones and forms**
- iPhones no longer zoom in when a field is tapped.
- Full-height screens allow for the address bar, so the bottom button is not hidden.
- Password managers get the right hints in sign-up, sign-in and reset.
- The Welcome example card waits while someone points at it or tabs to it.

**Two older faults fixed on the way:** the logo was squashed when the header was tight, and the numbers beside two charts were cut off.

## Looked at and left alone
- **White on the brand pink** (main buttons, active tab) is 4.27:1; the guideline is 4.5:1. `#DC1A6E` would pass at 4.76:1. Not changed, because `#E91E76` is the fixed theme colour. Raised with the user on 20 Dec; not answered, so left as it is.
- `Object.groupBy` in `SessionDetail.jsx` (the scanner's suggestion): phones with an older Chrome would lose the page.
- Google's phone-wide text scaling tag: the guide says not to use it while the page sets its own base size, which this app does on phones.

## Checked

A built copy was tested on this computer with made-up accounts and data (`build/app_ui/local_test/`), because the Base44 preview needs the owner's sign-in. 21 screens on a phone, 7 of them also in dark mode and on a desktop:

| axe 4.14 accessibility check, 35 page views | Before | After |
|---|---|---|
| Text contrast | 173 | 43, all white on the brand pink |
| Content outside a landmark, or no main landmark | 57 | 0 |
| Heading levels | 7 | 0 |
| Control with no name | 1 | 0 |
| **All** | **238** | **43** |
| Different page titles | 1 | 19 |
| Fields that make an iPhone zoom (phone views) | 14 | 0 |

- 26 behaviour checks with real keys and clicks pass: skip link, titles, bell, history filter, PDF export, failed sign-in, sign-up to the password step, dark start, high contrast, and 320 px phones with text at 150%.
- The production build passes. eslint reports the same 13 older unused imports.
- **Not tested:** a real phone, a real screen reader, Safari, real accounts, and the onboarding, review and admin screens beyond opening some of them. Axe finds only part of all accessibility problems, so this is not a claim that the app meets WCAG.
