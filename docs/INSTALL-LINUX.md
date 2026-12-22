# Install on Linux

## Requirements
- Linux x86_64 (tested on Bazzite/Fedora).
- FFmpeg and FFprobe available (`ffmpeg`, `ffprobe` on PATH).
- A desktop with Qt 6 support (Wayland or X11).
- ≈1 GB free disk for the uncompressed distribution.

## Install 2.1.7
1. Download from the [v2.1.7 release](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/tag/v2.1.7):
   - `FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz`
   - `SHA256SUMS.txt`
2. Verify and extract:
   ```bash
   sha256sum -c SHA256SUMS.txt --ignore-missing
   mkdir -p ~/Applications/FacePrivacyCCTV
   tar -xzf FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz -C ~/Applications/FacePrivacyCCTV
   ```
3. Run:
   ```bash
   ~/Applications/FacePrivacyCCTV/FacePrivacyCCTV.bin
   ```

The first start creates the user data directory under `~/.local/share/FacePrivacyCCTV`
(settings, autosave, patch history, private search indexes).

## Updates and rollback
Linux packages are updated through the signed manifest mechanism built into the
app (`updates/`): compatibility check, SHA-256 verification, checkpoint,
`--self-check` of the new version, and automatic rollback on failure.

Incremental update package for 2.1.6 → 2.1.7:
`package-2.1.6-to-2.1.7-linux.zip` (use it through the app's update dialog or
"Procurar pacote local…" if your build offers it).

Manual rollback: the updater keeps a checkpoint under
`~/.local/share/FacePrivacyCCTV/update_work/checkpoint-*`. The original 2.1.6
installation is never overwritten in place without a checkpoint.

## Troubleshooting
- **"ffmpeg não encontrado"**: install FFmpeg (`which ffmpeg ffprobe`).
- **No audio**: check the audio track with FFprobe and the system audio backend.
- **VA-API unavailable**: `vainfo`, permissions on `/dev/dri/renderD128`, groups
  `video`/`render`. The app falls back to libx264.
- **Slow interface with 4K**: reduce the AI analysis resolution in Settings.
