# M Player v0.4.0 — Desktop Edition

- Desktop File, Playback, View, Tools and Help menus, native window controls and About dialog.
- Rust and Tauri 2 backend with separate HTML, CSS and JavaScript UI source.
- External player integration removed; playback stays in M Player where supported.
- Timeline hover preview, playlist, equalizer, subtitles and mini mode retained.
- Lightweight NSIS Windows x64 installer and SHA-256 checksum only; no standalone HTML release.

Published as a regular Latest release, per distribution configuration. Windows runtime testing and installer-size measurement are still pending. WebView2 system codecs determine playback support; not all media formats or online links will play. Setup is unsigned and may download WebView2 if missing.
