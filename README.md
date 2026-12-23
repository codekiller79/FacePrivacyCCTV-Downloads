# FacePrivacy CCTV

<p align="center">
  <img src="assets/logo.png" alt="FacePrivacy CCTV logo" width="120">
</p>

**Selective CCTV anonymisation with mandatory human decisions.**

Developed by **Marco Serra**.

[![Latest release](https://img.shields.io/github/v/release/codekiller79/FacePrivacyCCTV-Downloads?label=release)](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases)
[![License](https://img.shields.io/badge/license-proprietary-blue.svg)](#license)

**English** · [Português (Portugal)](README.pt-PT.md) · [Español](README.es.md)

**Download statistics:** [docs/download-stats.md](docs/download-stats.md)

FacePrivacy CCTV is a desktop application for Linux and Windows (PySide6 +
OpenCV + FFmpeg) that detects faces and licence plates in CCTV footage, tracks
them over time, and lets the operator decide, element by element, what must be
anonymised and what may stay visible. **All video processing is local**: no
video, frame or face leaves the computer.

> The screenshots use synthetic test video and a public test face image. No
> private CCTV recording is shown.

## Screenshots

| Main window | Face detection and anonymisation |
| --- | --- |
| ![Main window with video, timeline and properties](assets/screenshots/main-window.png) | ![Face track marked for anonymisation](assets/screenshots/face-anonymisation.png) |

| Face search (experimental) | Visual forensic search |
| --- | --- |
| ![Face search dialog with candidate list](assets/screenshots/face-search.png) | ![Visual search dialog with results](assets/screenshots/visual-search.png) |

| Enlarged thumbnail | Detailed inspector |
| --- | --- |
| ![Hover preview of a result](assets/screenshots/visual-search-hover.png) | ![Inspector window with zoom and frame navigation](assets/screenshots/visual-search-inspector.png) |

| Forensic lab (classic) | Forensic lab (AI super-resolution) |
| --- | --- |
| ![Forensic lab with side-by-side comparison](assets/screenshots/forensic-lab.png) | ![Forensic lab using local AI super-resolution](assets/screenshots/forensic-lab-ai.png) |

![Export dialog](assets/screenshots/export.png)

## Features

### Stable
- **Face anonymisation**: local YuNet ONNX detection, temporal tracking and
  per-track decisions (anonymise / keep visible / pending). The AI never
  decides.
- **Licence-plate anonymisation** with a second independent ONNX engine
  (YuNet LPD, Apache 2.0). No OCR: plate numbers are never read or stored.
- **Manual review tools**: split/merge tracks, keyframes, manual masks, review
  intervals, confidence filters.
- **H.264 export** with independent verification (codec, resolution, duration,
  audio, frame count, full decode), optional AES-256-GCM password protection.
- **Human decision required** before export; export is blocked while any face
  is pending.
- **Projects** (`.fpcctv`), autosave/recovery, undo/redo, batch analysis.
- **Offline licensing** (Ed25519), 5-minute demo per installation, 30-day
  annual licences, update mechanism with checkpoint and rollback.
- **Interface in Portuguese (Portugal), English and Spanish**, switchable at
  runtime.
- **Optimised playback**: bounded decoder queue, correct pacing and no stale
  frames after a seek; 1080p at ~60 FPS with 100 masks in local benchmarks.

### Experimental
- **Face search (SFace, Apache 2.0)**: reference by photo or by a selected
  face; candidates are ranked for human review. Similarity is **not** proof of
  identity.
- **Visual forensic search (Tiny YOLOv3, MIT)**: query by object, estimated
  clothing/vehicle colour, time range, zone and minimum duration, over a
  private SQLite index.
- **Forensic image lab**: region selection, classic filters, multi-frame
  fusion, before/after comparison and a technical report with SHA-256.
- **Local AI super-resolution**: Sub-Pixel CNN (Apache 2.0) and optional
  Real-ESRGAN models when the weights are present locally (the Real-ESRGAN
  weights are **not** redistributed).
- **Magic Brush**: stroke-guided GrabCut segmentation with multi-cue tracking,
  safe stop on target loss and resume after correction.

### Known limitations
- AI processing runs on CPU. GPU ONNX providers (ROCm/MIGraphX, CUDA/TensorRT)
  are detected but not validated here; the app always says which backend is
  really used.
- Very small or occluded faces may be missed; manual masks are always
  available.
- The included plate model was trained on Chinese plates and may be weaker on
  Portuguese/EU plates.
- Super-resolution can create estimated details. It is never used to confirm
  identity, read plates or change anonymisation decisions automatically.
- Windows: the architecture is portable, but this 2.1.7 build was validated
  only on Linux. The latest Windows installer is 2.1.6.

## Requirements

| Category | Information |
| --- | --- |
| Operating systems | Linux x86_64 (Bazzite/Fedora tested); Windows 11 x64 for the 2.1.6 installer |
| Architecture | x86_64 |
| Processing | CPU (multi-threaded); GPU only for H.264 encoders proven by a real test (VA-API/NVENC when available) |
| GPU | AMD/NVIDIA acceleration only where a real backend is available; AI inference currently CPU |
| Video input | Formats accepted by FFmpeg/FFprobe (validated with H.264 MP4) |
| Export | H.264 (libx264; VA-API/NVENC when tested) |
| AI models | YuNet, YuNet LPD, UltraFace, BlazeFace, SFace, Sub-Pixel CNN, Tiny YOLOv3 |
| Internet | Not needed for video processing; only for activation/updates |
| Disk | ≈1 GB for the uncompressed Linux distribution (measured) |
| Memory | No official minimum measured; the development system has 48 GB RAM |
| License | Proprietary, `LicenseRef-proprietary` |

## Downloads

| Platform | Version | Link |
| --- | --- | --- |
| Linux x86_64 (full) | 2.1.7 | [FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz) |
| Linux update 2.1.6 → 2.1.7 | 2.1.7 | [package-2.1.6-to-2.1.7-linux.zip](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/package-2.1.6-to-2.1.7-linux.zip) |
| Windows 11 x64 | 2.1.6 | [FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.6/FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe) |
| Flatpak | 2.1.7 | [faceprivacy.flatpakrepo](https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo) |

All releases: <https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases>

## Installation

### Linux (native)

```bash
# 1. Download the tarball and SHA256SUMS.txt from the v2.1.7 release
sha256sum -c SHA256SUMS.txt --ignore-missing
tar -xzf FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz -C FacePrivacyCCTV
./FacePrivacyCCTV/FacePrivacyCCTV.bin
```

Updates use the signed manifest published with each release; the app keeps a
checkpoint and can roll back. See [docs/INSTALL-LINUX.md](docs/INSTALL-LINUX.md).

### Windows

Use the 2.1.6 installer above on Windows 11 x64. **There is no validated
Windows 2.1.7 build yet.** See [docs/INSTALL-WINDOWS.md](docs/INSTALL-WINDOWS.md).

### Flatpak

```bash
flatpak remote-add --user --if-not-exists faceprivacycctv \
  https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo
flatpak install --user faceprivacycctv io.github.codekiller79.FacePrivacyCCTV
flatpak update --user io.github.codekiller79.FacePrivacyCCTV
```

Signed OSTree repository (GPG) hosted on GitHub Pages. It is **not on
Flathub**. Details in [docs/INSTALL-FLATPAK.md](docs/INSTALL-FLATPAK.md).

## Documentation

- [Features and status](docs/FEATURES.md)
- [Install on Linux](docs/INSTALL-LINUX.md)
- [Install on Windows](docs/INSTALL-WINDOWS.md)
- [Flatpak](docs/INSTALL-FLATPAK.md)
- [Releases](docs/RELEASES.md)
- [FAQ](docs/FAQ.md)
- [Privacy](docs/PRIVACY.md)

## Privacy

All video, images and AI inference stay on the machine. No telemetry. No
cloud AI. The full statement is in [docs/PRIVACY.md](docs/PRIVACY.md).

> The software helps reduce exposure of personal data, but it is **not**
> automatically GDPR-compliant and does not guarantee perfect anonymisation.
> Legal assessment and responsibility for use rest with the operator.

## License

The application is **proprietary** (`LicenseRef-proprietary`). Use requires a
licence from the author. Third-party components and models keep their own
licenses; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) in the
application distribution.
