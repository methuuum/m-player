# M Player v0.3.0 — Lightweight Tauri Edition

- Tauri 2 + Rust desktop shell replaces Python/Qt packaging.
- Small-download NSIS strategy: shared WebView2, no bundled VLC or FFmpeg.
- Existing player UI, hover timeline preview, local equalizer, subtitles, playlist and settings.
- Native title bar, file picker, mini window and media file association configuration.
- Optional VLC fallback launches the separately installed app; embedded native decoding is not included.

**Test release:** Windows runtime has not been verified. The actual installer size is reported in Assets. Internet may be needed during setup if WebView2 is missing. Installer is unsigned. URL embeds and codecs are provider/system dependent. See README for requirements and limitations.
