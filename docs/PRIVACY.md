# Privacy

FacePrivacy CCTV is built for local processing of sensitive footage.

## What stays local
- Video decoding, frame processing, face/plate detection and tracking.
- Face embeddings (SFace) and visual-search indexes.
- Super-resolution inference and the forensic image lab.
- H.264 export and verification.

No video, frame, face crop, embedding or search index is uploaded.

## Network use
The application only uses the network for:
- Licence activation (offline serial or licence file; optional online check).
- Update checks against a signed HTTPS manifest.

There is no telemetry, analytics or cloud AI.

## Local data
- Projects (`.fpcctv`) store a reference to the video, tracks, decisions and masks.
- Face-search embeddings are cached in a private directory (0700, files 0600)
  and can be deleted from the search dialog.
- Reference photos are copied to a private directory (0700/0600) and deleted by
  "Clear search and references".
- Visual-search indexes are private SQLite files and can be deleted.
- Logs contain technical counters only, never images, names or paths.

## Human control
AI outputs are suggestions. Anonymisation decisions, export and any identity
judgement remain human. Enhanced images are clearly marked as AI-generated.

> This software helps reduce exposure of personal data but is not automatically
> GDPR-compliant and does not guarantee perfect anonymisation. Legal assessment
> and responsibility for use are the operator's.
