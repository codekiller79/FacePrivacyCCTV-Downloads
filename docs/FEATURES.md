# Features and status

Status key: **Stable** (validated in the 2.1.x line), **Experimental**
(available but under review), **Pending** (not available in this release).

## Video and playback
- **Stable**: MP4/AVI/MOV/MKV/M4V/TS/MTS/MPG via FFmpeg; real metadata;
  play/pause, frame step, speeds, timecode seek, zoom/pan; threaded decoding;
  bounded queue and correct pacing (no timestamp jumps).
- 1080p playback measured at ~60 FPS with 0/50/100 masks (local benchmark).

## Detection and tracking
- **Stable**: local YuNet ONNX face detection; independent YuNet LPD plate
  engine; temporal tracking by geometric association; multi-face/plate frames;
  configurable analysis resolution and confidence.
- **Stable**: conservative trajectory reconnection to reduce ID fragmentation,
  never merging two simultaneously visible people.
- **No biometric recognition or OCR**: plate numbers are never read or stored.

## Human decisions
- **Stable**: anonymise / keep visible / pending per trajectory; export blocked
  while anything is pending; split/merge, keyframes, manual masks, review
  intervals, filters; undo/redo.

## Anonymisation and export
- **Stable**: opaque black, strong pixelation or Gaussian blur; rectangle or
  ellipse; adjustable margin; applied to exported frames.
- **Stable**: H.264 MP4 export with independent verification, optional AES-256-GCM
  password protection, original files never modified.

## Face search (SFace)
- **Experimental**: reference from a photo or a selected face; local 128-d
  embeddings; candidates ranked by cosine similarity for human review.
- Similarity is not identity. The SFace threshold is only a suggestion.
- The SFace weights are Apache 2.0 (OpenCV Zoo).

## Visual forensic search
- **Experimental**: Tiny YOLOv3 (MIT) object detection; estimated upper/lower
  clothing and vehicle colours; queries by object, colour, time range, zone and
  minimum duration; private SQLite index with reuse and invalidation.
- Colours are estimates from approximate body regions, not proof of identity.

## Forensic image lab
- **Experimental**: rectangular selection, 2×/4×/8×, classic filters, multi-frame
  fusion with ECC alignment and sharpness selection, before/after comparison,
  technical report with source SHA-256 and parameter history.

## AI super-resolution
- **Experimental**: Sub-Pixel CNN (Apache 2.0) and optional Real-ESRGAN models
  when the weights are present locally. Real-ESRGAN weights are **not**
  redistributed.
- CPU inference through OpenCV DNN. AMD/NVIDIA ONNX providers are detected but
  not validated; the UI always reports the backend really used.
- Enhanced images are marked as AI-generated and are never used to confirm
  identity, read plates or change anonymisation decisions.

## Magic Brush
- **Experimental**: stroke-guided GrabCut segmentation, multi-cue tracking
  (optical flow, template, colour), safe stop when the target is lost, warning
  and resume after correction, per-keyframe polygon shape.

## Licensing, languages, projects
- **Stable**: offline Ed25519 licensing, 5-minute demo per installation, annual
  licences, update mechanism with checkpoint/rollback.
- **Stable**: Portuguese (Portugal), English and Spanish.
- **Stable**: `.fpcctv` projects, autosave/recovery, batch analysis.
