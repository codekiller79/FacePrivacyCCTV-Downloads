# Flatpak

## Status
- The **2.1.7 Flatpak** was built and tested on Bazzite with the
  `org.freedesktop.Platform` / `org.freedesktop.Sdk` **26.08** runtime.
- It is **not on Flathub**.
- No public HTTPS Flatpak repository is published yet. The build currently lives
  in a self-hosted local repository (`faceprivacycctv-origin`) on the developer
  machine, so there is no public `.flatpakrepo` link to give users.

## What was validated
- Clean install, graphical start on Wayland, opening a local video.
- Inside the sandbox: `--self-check`, `--self-test-media` (H.264 export),
  `--self-test-magic` and `--self-test-face-search` all pass.
- Update 2.1.6 → 2.1.7 and rollback to 2.1.6 in an isolated user installation.

## Update mechanism inside Flatpak
Native ZIP self-updates are **not** used inside Flatpak. The application detects
the sandbox and directs the user to Flatpak updates:

```bash
flatpak update io.github.codekiller79.FacePrivacyCCTV
```

## Future public repository
When a signed HTTPS OSTree repository is published, users will be able to add it
with a `.flatpakrepo` file:

```bash
flatpak remote-add --user --if-not-exists faceprivacycctv https://<repository>/faceprivacy.flatpakrepo
flatpak install --user faceprivacycctv io.github.codekiller79.FacePrivacyCCTV
```

That URL does not exist yet; do not claim it does.
