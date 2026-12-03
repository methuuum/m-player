<div align="center">
  <img src="assets/banner.svg" alt="M Player — Your media. Your way." width="100%" />
  <h1>M Player</h1>
  <p><strong>Less weight. More entertainment.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/version-0.3.0-9b8bff?style=for-the-badge" alt="Version" />
    <img src="https://img.shields.io/badge/Tauri-2-24C8DB?style=for-the-badge&logo=tauri&logoColor=white" alt="Tauri" />
    <img src="https://img.shields.io/badge/Rust-native-ED6A37?style=for-the-badge&logo=rust&logoColor=white" alt="Rust" />
    <img src="https://img.shields.io/badge/Windows-x64-0078D4?style=for-the-badge" alt="Windows" />
  </p>
  <p><a href="../../releases"><strong>Download M Player</strong></a> · <a href="#features">Features</a> · <a href="#build-from-source">Build</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="../../issues">Feedback</a></p>
</div>

---

## A new lightweight desktop experience

M Player combines a glass-inspired interface, local media playback, timeline previews and audio controls with a compact Tauri 2 desktop shell. Version 0.3.0 replaces the previous Python/PySide6/PyInstaller packaging with Rust and Windows' shared WebView2 runtime. No Python runtime, Qt, VLC or FFmpeg binaries are shipped in the installer.

> **Development preview:** Windows build and runtime testing are pending. The Tauri player uses WebView2 playback, not embedded libVLC. Optional installed VLC opens in a separate window. Exact installer size will be known after building.

![M Player interface](assets/web-preview.png)

*Screenshot of the inherited v0.2.0 browser UI; the Tauri edition adds native controls.*

## Features

| Capability | Tauri edition |
|---|---|
| Local video and audio, playlist, history, resume | WebView2-supported codecs |
| Timeline hover thumbnails | Supported, seekable media |
| 10-band equalizer, presets | Local playback |
| SRT / VTT subtitles, video filters, screenshot | In-player, subject to media support |
| Dark/light themes, shuffle, repeat, speed | In-player |
| Direct HTTP(S) media | Codec / server dependent |
| YouTube / Facebook | Provider embeds; external browser fallback |
| Native open dialog, custom title bar | Implemented; Windows testing pending |
| Mini mode | Native resizing and always-on-top; testing pending |
| Default media file associations | NSIS registration; choose manually in Windows Settings |
| MKV / AVI / HEVC / 4K | System codecs or optional external VLC; no blanket guarantee |
| Multiple audio tracks | WebView API dependent; external VLC for broader support |
| Hardware acceleration | WebView2 automatic; VLC launch toggle |
| Integrated libVLC / FFmpeg engine | Not included in this edition |

## Install

1. Open [Releases](../../releases) and select **v0.3.0**.
2. Download `M-Player-v0.3.0-Windows-x64-Setup.exe`.
3. Check the SHA-256 hash against `SHA256SUMS.txt`, then run the installer.
4. The setup uses the system WebView2 runtime; if missing, setup downloads it and requires internet access. Local playback does not require internet after setup.
5. Optionally install [VLC x64](https://www.videolan.org/vlc/) in its standard Program Files location. Open media through M Player's native **Open files** dialog and select **VLC ↗** for additional formats. Dragged files may need to be reopened through the dialog for VLC fallback.
6. To choose M Player as a default, open Windows Settings → Apps → Default apps and select supported file types. The installer registers associations, but does not override your choices.

The installer is unsigned. Windows may display publisher warnings. Inspect the source and checksums before running. YouTube/Facebook embeds may be blocked by privacy, DRM, origin or provider restrictions; use the source link in those cases.

## Build from source

Windows 10/11 x64, Rust stable (MSVC), Node.js 22, Visual Studio C++ Build Tools and WebView2 are required for development.

```powershell
npm install
npm run dev
npm run build -- --target x86_64-pc-windows-msvc --bundles nsis
```

Installer output: `src-tauri/target/x86_64-pc-windows-msvc/release/bundle/nsis/`.

For browser-only testing, open `web/index.html` in Chrome. No install needed; native integration is hidden in the browser.

## GitHub release

See [Publishing guide](docs/GitHub-Publish.md). The included workflow builds a Windows x64 NSIS setup, web preview and SHA-256 checksums. It can publish a release automatically. Public visibility depends on repository visibility; pre-release is the default until tested.

## Technology

| Layer | Stack |
|---|---|
| UI | Vanilla HTML, CSS, JavaScript |
| Desktop | Tauri 2, Rust |
| Playback | WebView2 / HTMLMediaElement, Web Audio |
| Additional formats | Optional external VLC |
| Distribution | NSIS, GitHub Actions |

## Roadmap

- [x] Tauri desktop migration source
- [x] Preserve browser player features
- [x] Lightweight installer workflow
- [ ] Windows runtime validation and measured installer size
- [ ] Integrated optional native playback engine
- [ ] Signed installer and auto-update

## License & credits

Created by **Methum TP**. A project license has not yet been selected; public visibility alone is not an open-source license. Dependencies retain their own licenses. Review [third-party notes](docs/Third-Party.md) before distribution.

<div align="center"><strong>M Player · Your media. Your way.</strong></div>
