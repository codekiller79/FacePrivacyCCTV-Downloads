# Install on Windows

## Requirements
- Windows 11 x64.
- FFmpeg/FFprobe available to the application (bundled or on PATH, depending on
  the build).

## Latest Windows build
The latest Windows installer is **2.1.6**:
[FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.6/FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe)

**There is no validated Windows 2.1.7 build.** The 2.1.7 release is Linux only.
Do not install the Linux tarball on Windows.

## Installation
1. Download the `.exe` installer.
2. The installer is not code-signed with a commercial certificate; Windows
   SmartScreen may show a warning. Verify the SHA-256 published in the release
   before running it.
3. Run the installer and start FacePrivacy CCTV from the Start menu.

## Updates
The Windows package uses the same signed-manifest updater with checkpoint and
rollback. Windows update builds are validated separately with
`packaging/windows/patch_e2e.py` on a real Windows machine.

## Limitations
- Windows support is prepared in the code but this documentation cannot claim
  Windows 2.1.7 validation.
- GPU acceleration depends on the available encoders and ONNX providers; the app
  reports what is really used.
