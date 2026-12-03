<div align="center">
  <img src="assets/banner.svg" alt="M Player — Your media. Your way." width="100%" />
  <h1>M Player</h1>
  <p><strong>Your media. Your way.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/version-0.6.0-9b8bff?style=for-the-badge" alt="Version" />
    <img src="https://img.shields.io/badge/Tauri-2-24C8DB?style=for-the-badge&logo=tauri&logoColor=white" alt="Tauri" />
    <img src="https://img.shields.io/badge/Rust-native-ED6A37?style=for-the-badge&logo=rust&logoColor=white" alt="Rust" />
    <img src="https://img.shields.io/badge/Windows-x64-0078D4?style=for-the-badge" alt="Windows" />
  </p>
  <p><a href="../../releases/latest"><strong>Download latest release</strong></a> · <a href="#features">Features</a> · <a href="#build-from-source">Build</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="../../issues">Feedback</a></p>
</div>

---

## Built for the desktop

A lightweight Windows media player with a premium glass-inspired design, desktop menu bar, native window controls and a Rust-powered Tauri shell. Version 0.6.0 removes the large branding header to prioritize video. The native Windows title bar and a slim desktop toolbar retain the original M Player identity. External player integration and standalone HTML release remain removed. The HTML, CSS and JavaScript frontend is embedded in the Tauri executable.

<img src="assets/m-player.png" alt="Original M Player app icon" width="80" />

The new slim toolbar includes Compact and Settings. Lock the playback bar to keep it visible, or unlock it to auto-hide after three seconds of inactivity. Mouse movement reveals it. Fullscreen always auto-hides its controls.

## The M app family

M Player and M Capture share a desktop identity: native window chrome, dark premium toolbar, app-specific M mark, app-specific styling and Compact / Settings controls; M Player uses a slim video-first toolbar. See [family design guide](docs/M-App-Family.md) for future applications.

## Features

| Capability | Desktop Edition |
|---|---|
| Local video and audio | WebView2-supported codecs |
| Timeline preview | Hover thumbnails for seekable supported media |
| Sound | 10-band equalizer and presets for local media |
| Library | Playlist, recent history and resume positions |
| Playback controls | Speed, shuffle, repeat, fullscreen, picture-in-picture, lockable 3-second auto-hide |
| Subtitles | SRT / VTT, subtitle delay |
| Picture | Brightness, contrast, saturation, screenshots |
| Online media | Direct HTTP(S) media and supported YouTube/Facebook embeds |
| Desktop integration | File picker, native title bar, menus, mini mode, file associations |
| Themes | Dark and light |

**Playback limits:** M Player uses the system WebView2 media engine. MKV, AVI, HEVC, multiple audio tracks and 4K depend on codecs, hardware and WebView2 support. There is no external player fallback and no bundled native decoder. Protected or restricted online videos may not play; the original source link is available when applicable. Hardware acceleration is managed by the system runtime.

## Install

1. Open [Latest release](../../releases/latest).
2. Download `M-Player-v0.6.0-Windows-x64-Setup.exe`.
3. Verify the checksum in `SHA256SUMS.txt` and run the installer.
4. Launch M Player from the Start menu. Choose media through File → Open files.
5. To choose M Player as your default, use Windows Settings → Apps → Default apps. The installer registers supported associations without overriding user preferences.

Requires Windows x64 and Microsoft WebView2; if missing, setup downloads the runtime. The installer is unsigned and may show publisher warnings. Actual size and Windows runtime compatibility must be verified after the CI build.

## Build from source

Requires Node.js 22, Rust stable MSVC, Visual Studio C++ Build Tools and WebView2.

```powershell
npm install
npm run dev
npm run build -- --target x86_64-pc-windows-msvc --bundles nsis
```

Or run `Build-Windows.bat`. Output: `src-tauri/target/x86_64-pc-windows-msvc/release/bundle/nsis/`.

```text
web/
  index.html       Application layout
  styles.css       Interface and theme
  player.js        Playback and desktop controls
  controls.js      Playback bar visibility controller
src-tauri/
  src/main.rs      Rust backend and native integration
  tauri.conf.json  Windows packaging and app configuration
.github/workflows/windows-release.yml
```

## Release pipeline

The workflow builds the x64 NSIS installer, generates its SHA-256 checksum and publishes a normal **Latest** release on a public repository when triggered from main with Publish enabled or by a matching version tag. No separate HTML asset is uploaded. See [Publishing guide](docs/GitHub-Publish.md).

## Version history

| Version | Edition |
|---|---|
| **0.6.0** | **Cinema Controls Edition — slim toolbar, lock and auto-hide** |
| 0.5.0 | Unified Desktop Edition — M family toolbar and consistent app icon |
| 0.4.0 | Desktop Edition — separated UI source, desktop menus, EXE-only releases |
| 0.3.0 | Lightweight Tauri Edition |
| 0.2.0 | Advanced Playback |
| 0.1.0 | Initial Player |

## Roadmap

- [x] Tauri desktop migration and lightweight packaging
- [x] Desktop menus, source separation and latest-release workflow
- [ ] Windows runtime verification and measured installer size
- [ ] Broader integrated media decoder support
- [ ] Signed installer and automatic updates

## Credits & licensing

Developed by **Methuuum**. No project license has been selected. Public repository visibility does not grant an open-source license. Review [third-party notes](docs/Third-Party.md) before redistribution.

<div align="center"><strong>M Player · Your media. Your way.</strong></div>
