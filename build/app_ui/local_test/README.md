# See and test the app without signing in

The Base44 preview sits behind the owner's sign-in, so these scripts test a **built copy** of the app on this computer. All answers from the server are made up. No real account or patient record is used, and nothing is sent to the live app.

1. Build in the Base44 sandbox: `npx vite build --outDir /tmp/after`.
2. Pack it (`tar cJf`, then `base64 -w0`), save the command's output file, and unpack it here with `unpack.py <folder> <output file>`.
3. Get the accessibility checker: `npm pack axe-core` in a temporary folder.
4. Run:
   - `audit.py <built folder> <output folder> <axe.min.js> all`: 21 screens on a phone, 7 of them also in dark mode and on a desktop. It saves after every page. Run it again to finish the rest.
   - `report.py <output folder> 12`: the summary.
   - `behave.py <built folder> <output folder>`: uses the app with the keyboard and mouse (skip link, bell, sign-in, sign-up, PDF, dark mode, 150% text).

On this PC, opening and closing Chrome is the slow part, so run one at a time. Pictures come from made-up data: never use them in a paper as real screens.
