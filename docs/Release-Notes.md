## M Player v0.2.0 — Advanced Playback

**Development pre-release.** Separate browser and Windows native implementations.

### What's new
- Timeline hover thumbnail previews for supported local video files.
- Direct media URL playback and provider embeds (web) / browser fallback (native).
- 10-band audio equalizer, audio-track selection where supported, compact mode.
- Windows prototype: VLC playback, optional FFmpeg thumbnails, custom title bar,
  hardware-decoding setting and optional default-player registration.

### Downloads
- **Windows x64 ZIP:** extract the complete folder and run `MPlayer.exe`.
  Requires separately installed 64-bit VLC 3.x; FFmpeg is optional for thumbnails.
- **Web HTML:** open in Chrome; online embeds may require an HTTP origin.
- **SHA256SUMS.txt:** checksums of the downloadable files.

### Known limitations
Windows runtime has not yet been verified. The build is unsigned and portable,
not an installer. Native feature parity with the web UI is incomplete. YouTube
and Facebook embeds are subject to provider restrictions; native opens these
webpages externally. Not all URLs, codecs or DRM-protected media will play.
