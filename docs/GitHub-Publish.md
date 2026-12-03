# Publish M Player v0.6.0

1. Back up or clone the existing repository. Replace the old project files with this ZIP, including hidden `.github` files. Remove old Python scripts, obsolete workflows, and the old monolithic frontend if located elsewhere. Preserve `.git` history.
2. Review all existing files and commits for private data. If the repository is private, use Settings → General → Danger Zone → Change repository visibility → Make public.
3. Commit to main: `Release M Player v0.6.0 - Cinema Controls Edition`.
4. Actions → Build & Publish Tauri Windows Release → Run workflow → main → leave Publish enabled. Alternatively push a matching `v0.6.0` tag. Use only one publishing trigger for the same version. Existing releases are not overwritten; increment version for a new build.
5. The successful build publishes a normal release using `--latest --prerelease=false --draft=false`. The only uploaded custom assets are the setup EXE and SHA256SUMS.txt. GitHub may still display its own generated source archives.
6. Open Releases → Latest, install and test on Windows. Public visibility is controlled by repository settings; this workflow does not modify repository visibility. Old release assets are not deleted automatically. If you want to remove an old HTML asset, edit that specific old release and delete the asset manually.

Windows test checklist: launch, native file picker, drag-and-drop, playback, hover preview, subtitles, equalizer, mini mode, menu actions, window controls, file associations, default apps, uninstall and installer size. Verify signing and licensing before wider distribution.
