# Work browser (for Claude Code)

Set up 30 Nov 2026. A separate Chrome that Claude Code drives with Playwright over the Chrome DevTools Protocol. It is not the everyday Chrome profile and not the Claude in Chrome extension.

- **Port:** 9334, localhost only (127.0.0.1). Its own profile folder: `C:\ClaudeWorkBrowser\profile`.
- **Start it** (does nothing if it is already running):
  `powershell -NoProfile -ExecutionPolicy Bypass -File C:\ClaudeWorkBrowser\start-work-browser.ps1`
- **Sign in by hand** in that window to the sites Claude should use. Claude never asks for or types passwords; the logins stay in that profile.

## Rules for Claude
- Connect with `connect_over_cdp("http://127.0.0.1:9334")` and use the existing context and tabs, never a new context.
- Read and report by default. Send, publish, delete or save settings only when asked.
- Keep few tabs open; never run two Chromes at once; never kill processes.
- Never drive another project's debug port.
- On Windows, write scripts with the Write tool, not bash heredocs.
- Never put passwords, API keys or tokens in notes.
