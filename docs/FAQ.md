# FAQ

**Does FacePrivacy CCTV send my videos anywhere?**
No. Video decoding, AI inference and export run locally. Only licence
activation and update checks use the network.

**Does the AI decide who is anonymised?**
No. It only detects and tracks. Every decision is taken by the operator.

**Does it recognise people?**
No biometric identification. The experimental face search ranks candidates for
human review; similarity is not proof of identity.

**Does it read licence plates?**
No OCR. Plates are detected only to mask them; numbers are never read or stored.

**Can I use it on Windows?**
The latest Windows installer is 2.1.6. There is no validated Windows 2.1.7 build
yet.

**Is it on Flathub?**
No. A 2.1.7 Flatpak was built for self-hosted distribution, but no public
repository is published yet.

**Which AI models are included?**
YuNet, YuNet LPD, UltraFace, BlazeFace, SFace, Sub-Pixel CNN and Tiny YOLOv3.
Real-ESRGAN, ArcFace and VGG16 are not redistributed (unclear weight licences).

**Is it GDPR compliant?**
It helps reduce data exposure, but compliance depends on how you use it. The
operator is responsible for the legal assessment.

**Why is the export blocked?**
Every detected face must be marked "anonymise" or "keep visible" before export.

**What happens when the demo ends?**
After 5 minutes of use per installation, AI, editing and export are blocked.
Saving projects still works and originals are never modified.

**Where are settings stored?**
Linux: `~/.local/share/FacePrivacyCCTV` (and the standard config directory for
settings). The app shows its data directory in update/error messages.

**Can super-resolution recover a face or a plate?**
It can create plausible details, not proof. AI-enhanced images are marked and
must never be used as definitive evidence.
