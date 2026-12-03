<div align="center">
  <img src="assets/banner.svg" alt="M Player — Your media. Your way." width="100%" />

  <h1>M Player</h1>
  <p><strong>A modern media player for your everyday entertainment.</strong></p>
  <p>
    <img alt="Version 0.2.0" src="https://img.shields.io/badge/version-0.2.0-9b8bff?style=for-the-badge" />
    <img alt="Windows x64" src="https://img.shields.io/badge/Windows-x64-0078D4?style=for-the-badge&logo=windows&logoColor=white" />
    <img alt="Development pre-release" src="https://img.shields.io/badge/status-pre--release-f678ae?style=for-the-badge" />
    <img alt="VLC engine" src="https://img.shields.io/badge/engine-VLC-FF8800?style=for-the-badge&logo=vlcmediaplayer&logoColor=white" />
  </p>
  <p><a href="../../releases"><strong>Download</strong></a> · <a href="#features">Features</a> · <a href="#getting-started">Getting started</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="../../issues">Feedback</a></p>
</div>

---

## Overview

**M Player** brings a glass-inspired media interface, local playback, timeline thumbnails and customizable audio controls into a single project. Choose the lightweight browser preview or the experimental Windows native player powered by VLC.

> **Development pre-release:** the web and native players are separate implementations. The native build is not yet Windows-runtime validated and does not include every web feature.

## Web preview

![M Player v0.2.0 browser interface](assets/web-preview.png)

*Actual browser UI captured from the included HTML preview.*

## Features

| Capability | Browser preview | Windows native prototype |
| :--- | :---: | :---: |
| Local video and audio | ✓ | ✓ |
| Timeline hover thumbnails | ✓ | Optional FFmpeg; local files |
| Direct HTTP(S) media | Browser codecs | VLC-supported streams |
| YouTube / Facebook | Provider embeds | Opens external browser |
| MKV / AVI / HEVC / 4K | Codec dependent | VLC / hardware dependent |
| 10-band audio equalizer | Local media | VLC audio engine |
| Multiple audio tracks | Browser API dependent | VLC track selector |
| Compact mode | In-page / PiP | Always-on-top window |
| Custom window title bar | — | ✓ |
| Hardware-decoding setting | — | Restart required |
| Default player registration | — | Optional script |
| Themes, history, subtitles, playback speed, screenshots | ✓ | Not yet ported |

## Getting started

### Windows 10 / 11 (64-bit)

1. Visit the repository's [Releases](../../releases) page and select the latest development pre-release.
2. Download `M-Player-v0.2.0-Windows-x64.zip` and extract the entire folder.
3. Install [64-bit VLC 3.x](https://www.videolan.org/vlc/). For timeline thumbnails, optionally install [FFmpeg](https://ffmpeg.org/download.html) and add it to PATH (or place `ffmpeg.exe` next to the player).
4. Launch `MPlayer.exe`. Keep all the files in the extracted folder together.

The Windows build is **portable and unsigned**, not a standalone installer. Check the release checksums and source before running downloaded software. VLC and FFmpeg are not bundled. The VLC build and device hardware determine codec and resolution support.

### Browser preview

Open `index.html` in Chrome, or download the HTML asset from Releases. For online embeds, run `Run-Web-Preview.bat` with Python installed to serve the UI on localhost. You can also open the HTML with any compatible browser for local files.

YouTube and Facebook embedding depends on the provider, video privacy, geographic restrictions and browser origin. Private, DRM-protected, embedding-disabled and arbitrary webpage URLs are not guaranteed to play. The source link provides a fallback to the original site.

### Default player

From the extracted Windows folder, run the reviewed `Register-DefaultPlayer.ps1` script in PowerShell, then select M Player manually in **Settings → Apps → Default apps**. Registration is per-user and does not override protected Windows preferences.

## Build from source

Requirements: Windows x64, Python 3.12, VLC 3.x x64. Optional FFmpeg for native thumbnails.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe desktop.py
```

Or use `Run-Desktop.bat`. To package the executable, run `Build-Windows.bat`; output is `dist/MPlayer/MPlayer.exe` with its supporting folder.

### GitHub Actions release workflow

Open **Actions → Build & Publish Windows Release → Run workflow**. Leave `publish` enabled to create a pre-release after packaging, or disable it to build artifacts only. The workflow uses `VERSION` for the tag, checks Python syntax, builds a Windows x64 one-folder executable, packages the Windows ZIP and web HTML, generates SHA-256 checksums and uploads the assets. A matching `v*` tag push also triggers the workflow. Existing release tags are not overwritten by the publishing step.

See [Publishing guide](docs/GitHub-Publish.md) and [Technical guide](docs/Technical-Guide.md) for details.

## Technology

| Layer | Technology |
| :--- | :--- |
| Web | HTML, CSS, JavaScript, Web Audio API |
| Desktop | Python, PySide6 / Qt |
| Playback | libVLC via python-vlc |
| Frame extraction | External FFmpeg |
| Packaging | PyInstaller, GitHub Actions |

## Roadmap

- [x] Web preview and local media playback
- [x] Timeline hover preview and advanced audio controls
- [x] Native playback prototype and Windows packaging workflow
- [ ] Windows runtime and codec compatibility testing
- [ ] Full native feature parity with web player
- [ ] Standalone installer and automatic updates
- [ ] Signed Windows distribution

## Project status & licensing

Browser playback smoke-tested for selected local features in the earlier development build. Native Python syntax validated; the Windows executable, VLC integration, GPU decoding and default registration still require Windows testing. See [technical notes](docs/Technical-Guide.md). Public binary distribution requires reviewing third-party redistribution obligations. No project source license has been selected; see [third-party notices](docs/Third-Party.md).

<div align="center">
  <sub>Created by Methum TP · M Player · Your media. Your way.</sub>
</div>
