# M Player v0.2.0 — Web Preview + Native Prototype

Two separate implementations are included. The browser version retains the v0.1 interface and features; the Windows prototype has a separate Qt interface and does not yet have full feature parity with the web version (subtitles UI, recent history, resume, screenshot, themes, playback speed, and shuffle/repeat are not carried over to the native prototype).

## Browser (first test)
- Open `index.html` in Chrome for local playback, or run `Run-Web-Preview.bat` with Python 3 installed for a loopback HTTP origin (recommended for online embeds). Keep the console open. No media is uploaded to the local server.
- Open a local video and hover over the seek bar. A separate muted video seeks to the hovered position. The actual video continues playing uninterrupted. Remote direct-file preview depends on seekability and browser support.
- Settings → Audio engine: enable the 10-band equalizer, choose presets or adjust sliders. EQ is intentionally local-only to avoid muting cross-origin streams. Multiple audio tracks are selectable only on browsers exposing the HTML AudioTrackList API. Chrome may not expose this.
- Open URL supports direct HTTP(S) media, YouTube video URLs (watch, shorts, live, youtu.be), and public Facebook video embeds. The provider controls its own playback; custom timeline preview, equalizer, subtitle, screenshot and custom seek do not apply to these embeds. Facebook share/short URLs may fail to embed. The source button opens the original page. DRM, private, geo-blocked, login-only, embedding-disabled, generic web pages and other restricted sources are not guaranteed. YouTube may reject file:// origins (error 153), and localhost playback is not guaranteed either.
- Mini is an in-page compact layout; Picture-in-Picture is the floating browser video feature.

## Native Windows prototype
Requirements: Windows 10/11 x64, 64-bit Python 3, 64-bit VLC **3.x** installed in the standard VideoLAN folder (or set `VLC_HOME`), optional FFmpeg on PATH for local hover thumbnails. Download dependencies from official sources: https://www.python.org/downloads/ , https://www.videolan.org/vlc/ , https://ffmpeg.org/download.html .
1. Extract the ZIP. Install the prerequisites.
2. Run `Run-Desktop.bat` (first run needs internet for Python dependencies).
3. Open MKV/AVI/HEVC/4K files supported by your VLC build and hardware. Direct network streams are passed to VLC. YouTube/Facebook pages open in the external browser, not inside native VLC.
4. Audio track dropdown uses VLC track IDs. Equalizer controls VLC's ten audio bands. Settings hardware toggle saves the decoder setting; restart the app to apply. Mini toggles a compact always-on-top window; custom title bar supports drag/minimize/maximize/close.
5. Run `Build-Windows.bat` to generate `dist/MPlayer/MPlayer.exe`. Keep its entire folder. This is a PyInstaller one-folder build, not a standalone offline installer. VLC and FFmpeg are external prerequisites.
6. Optional default player registration: after building, open PowerShell in this folder and run `powershell -File .\Register-DefaultPlayer.ps1` (or unblock the reviewed script if Windows blocks downloaded scripts). It registers M Player for the current user, opens Windows Default apps, and leaves the final choice to you. Do not move the executable after registration without re-registering.

## Validation
- Browser JavaScript syntax checked; Chromium smoke test loaded an 8-second local WebM, sought a preview to ~2.25 s, applied bass boost, toggled mini layout, and constructed a YouTube embed URL with no JavaScript page errors. External network playback was not verified. The test used HTML content injection because the environment blocks direct browser navigation.
- Native Python syntax checked only. The Windows executable, actual VLC runtime, hardware acceleration, alternate audio tracks, default registration, and FFmpeg preview integration are not yet Windows-tested.
