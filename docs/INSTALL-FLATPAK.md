# Flatpak

## Status
- The **2.1.7 Flatpak** is built, signed and publicly hosted.
- It is **not on Flathub**.
- Runtime: `org.freedesktop.Platform` **26.08**.
- Repository: signed OSTree repository (GPG) on GitHub Pages.

## Install

```bash
flatpak remote-add --user --if-not-exists faceprivacycctv \
  https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo
flatpak install --user faceprivacycctv io.github.codekiller79.FacePrivacyCCTV
```

Update:

```bash
flatpak update --user io.github.codekiller79.FacePrivacyCCTV
```

The `.flatpakrepo` file:
<https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo>

GPG fingerprint of the repository signing key:
`D76AE460B4D1860C6471A678F8BACE058BA6BC56`

## Update mechanism inside Flatpak
Native ZIP self-updates are **not** used inside Flatpak. Use `flatpak update`.

## Validated
- Public HTTPS repository reachable (summary, summary.idx, config, `.flatpakrepo`).
- Fresh install from the public `.flatpakrepo` URL with GPG verification.
- Application self-checks inside the sandbox (`--self-check`,
  `--self-test-media`, `--self-test-magic`, `--self-test-face-search`).
- Offline execution under `bwrap --unshare-net` after installation.
- Tampered OSTree commit rejected with "BAD signature".
- Update and rollback were validated with a signed local copy of the repository
  (the public repository publishes the latest version).

## Privacy
Flatpak permissions are declared in the application manifest. The app processes
video locally; licence activation and updates are the only network operations.
