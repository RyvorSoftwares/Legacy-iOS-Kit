# Legacy iOS Kit — Phase 0

A small, source-linked Objective-C/UIKit SDK for independent rootful iOS 9 applications (iPad 2 / ARMv7). No shared installed dylib, hooks, daemon, cloud account or Apple developer membership. Each application owns its bundle, data, package and release cycle.

## Quick start
1. In an application repository, add this private repository as a submodule at `vendor/Legacy-iOS-Kit`, and commit the tested submodule SHA. Never fetch main at build time. CI needs read-only access to the private submodule (e.g. a narrowly scoped token or deploy key).
2. Copy the example Makefile pattern, choosing modules as needed, and import the individual public headers. Use the existing iOS 9.3 SDK and ARMv7 toolchain from CueSheet.
3. Run `make package FINALPACKAGE=1 THEOS_PACKAGE_FORMAT=deb THEOS_PACKAGE_COMPRESSION=gzip`. Verify the output with `python3 vendor/Legacy-iOS-Kit/scripts/verify_package.py packages/your.deb --package your.package.id --app YourApp`.
4. Test on device before publishing to Zebra. See docs/contract.md and docs/distribution.md.

The example is a smoke-test application, not a production app. No kit runtime package needs to be installed on the iPad. First-party apps may use different UI designs, storage schemas and network backends.

## Modules
| Module | Provides |
| --- | --- |
| Core | Version, namespaced preferences, redaction-safe error codes |
| Network | Injectable transport, cancellable JSON requests, HTTPS default |
| Secrets | Injectable credential store, Keychain implementation |
| UI | Optional palette, labels and buttons |
| Discovery | Optional Bonjour browsing, explicit lifecycle |

Network depends on Core; all other modules are independently selectable. Pairing, persistent sync, background audio, speech, and service-specific authentication belong in app adapters, not the shared core. See docs/contract.md for compatibility rules and current limitations.
