# Changelog

## v0.6.0 — Cinema Controls Edition

- Removed the large identity header; retained native title bar and moved Settings and Compact into the slim menu toolbar.
- Added a lock/unlock icon immediately after playback speed.
- Unlocked local playback controls hide after 3 seconds of inactivity; movement reveals them without interrupting playback.
- Fullscreen uses the complete playback bar, automatically hides controls and cursor, and restores the previous lock setting on exit.
- Added dedicated JavaScript visibility controller, CSS transitions and automated policy tests.

## v0.5.0 — Unified Desktop Edition

- Native Windows title bar with OS window controls, matching M Capture.
- Shared M family toolbar with Compact and Settings controls.
- Original purple M icon reused for splash, header, About, favicon, app bundle and NSIS installer.
- File, URL and playlist shortcuts moved to the desktop menu row; playback features retained.
- Normal Latest release, Windows setup EXE and SHA-256 only.

| Version | Edition | Notes |
|---|---|---|
| 0.4.0 | Desktop Edition | Native window shell, desktop menus, separate HTML/CSS/JS source, external player removed, latest normal release, installer and checksum only. |
| 0.3.0 | Lightweight Tauri | Rust shell, NSIS and WebView2, optional external player. |
| 0.2.0 | Advanced Playback | Timeline previews, equalizer and URL embeds. |
| 0.1.0 | Initial Player | Initial media player, playlists and themes. |
