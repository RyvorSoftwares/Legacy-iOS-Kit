# Build and distribution

Use the Linux/Theos setup in the smoke workflow, based on CueSheet. Toolchain URLs currently follow upstream; record exact revisions and artifact hashes before a production release. Obtain SDKs lawfully; this repository does not redistribute them.

Every app must own a unique control Package, Info.plist CFBundleIdentifier and application name. Keep identifiers stable on upgrade, increase Debian Version, use iphoneos-arm, /Applications and firmware (>= 9.0), firmware (<< 11.0). Use rootful uicache lifecycle scripts as in CueSheet. No shared kit dependency in control. Do not erase app data during upgrade/uninstall scripts.

Build and verify the .deb in CI. Inspect the package, install and upgrade on real hardware, test rotation, offline mode and low-memory behavior, confirm credentials are not written to preferences. Publish only verified production packages to RyvorSoftwares/Zebra-Repo (https://zebra.ryvor.co.uk/), under debs/, using its existing indexing/deploy workflow. Use a scoped write token only in the release job, never in PR tests. Avoid overwriting concurrently published packages; rebase/retry on push conflict. Never publish the example or kit itself.
