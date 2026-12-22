# Releases

All builds: <https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases>

| Version | Linux | Windows 11 x64 | Notes |
| --- | --- | --- | --- |
| **2.1.7** | Yes (full tarball + 2.1.6 update package) | No validated build | Face search (SFace), visual forensic search, forensic lab, AI super-resolution, Magic Brush tracking, playback performance. |
| 2.1.6 | Yes | Yes (installer) | Previous stable line. |
| 2.1.5 | Yes | Yes | |
| 2.1.4 | Yes | Yes | |
| 2.1.3-test | Yes | No | Test build. |

## 2.1.7 (Linux)
- Release: [v2.1.7](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/tag/v2.1.7)
- Assets: Linux tarball, incremental update package 2.1.6 → 2.1.7, signed update
  manifest, SHA256SUMS.
- Flatpak 2.1.7 built and tested; no public repository yet.

## Verification
Each release publishes `SHA256SUMS.txt`. The update manifest is signed
(Ed25519) and the application verifies it with its built-in public key before
installing any package.

## Rollback
The native updater creates a checkpoint before applying a patch and restores it
if the new version fails `--self-check`. Older releases remain downloadable and
are never deleted automatically.
