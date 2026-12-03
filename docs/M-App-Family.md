# M app family — shared design standard

Use this design for future M desktop apps, including M Capture and M Player.

- **Window:** OS-native Windows caption bar with the app-specific icon, title, minimize, maximize and close. Do not duplicate caption controls in the app toolbar.
- **Identity toolbar:** left-aligned 56 px app icon, bold Segoe UI app name, uppercase product descriptor and version; right-aligned Compact (when useful) and Settings controls. Normal toolbar height 92 px; adapt at smaller widths.
- **Visual language:** dark midnight base, subtle violet accent glow, low-contrast borders, rounded controls and clean spacing. Light theme when supported. App-specific accent color may differ (M Player purple, M Capture pink).
- **Icons:** use the same original mark within each app for splash, header, About, favicon, taskbar, executable, shortcut and installer. Maintain a PNG master plus multi-resolution ICO. Do not replace the mark with a plain text M.
- **Desktop UX:** native file dialogs, sensible keyboard shortcuts, Compact mode where applicable, accessible controls and no redundant window actions.
- **Release:** versioned source, changelog, consistent README, GitHub Actions Windows installer and checksum. Publish a normal Latest release when requested. Do not distribute standalone HTML as an end-user asset for desktop-only apps.

Reference implementation: `web/index.html` toolbar, the M family CSS block in `web/styles.css`, and the Tauri configuration in `src-tauri/tauri.conf.json`.

## Media-player exception (v0.6.0)
M Player uses a slim desktop menu instead of a large identity header to maximize video area. Retain the native title bar, original app icon, shared styling, Compact and Settings. Other M apps may retain their full identity header.
