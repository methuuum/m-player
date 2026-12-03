# Publish M Player on GitHub

1. Create a repository named `m-player` (private while testing is recommended).
2. Extract the GitHub-ready ZIP. Upload all files at the root, including `.github/workflows/windows-release.yml` and `.gitignore`. GitHub's browser uploader may omit hidden folders: verify the workflow file is visible, or use Git CLI.
3. For Git CLI, open the extracted directory in a terminal and run `git init`, `git add .`, `git commit -m "Release M Player v0.2.0"`, `git branch -M main`, `git remote add origin https://github.com/YOUR-USERNAME/m-player.git`, then `git push -u origin main`. For an existing repository use a normal checkout and commit instead of initializing again.
4. Open Actions → Build & Publish Windows Release → Run workflow. Choose the default branch and leave `publish` enabled for a pre-release. If Actions are disabled, enable them in repository settings. Repository/organization policy must allow the workflow's `contents: write` permission for release publishing.
5. Check the run log. On success, open Releases → v0.2.0. The portable Windows ZIP, HTML and checksum list should appear. You can also obtain the files from the workflow's Artifacts section.
6. Test on Windows 10/11 x64 with VLC and optional FFmpeg installed. Only mark the release stable after validation and review third-party redistribution terms.

If rerunning an already published version, disable `publish` to build only, or change VERSION, release notes and README for a new version. The workflow does not replace an existing release.

The workflow packages but does not run playback tests on Windows. No signing or installer is included.
