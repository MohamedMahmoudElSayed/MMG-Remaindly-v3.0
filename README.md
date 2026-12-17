# Remindly V3

Local-first reminders by MMG (Mining & Minerals Geochemistry & Minerals Processing & Metallurgy). Flutter, one codebase for Android, iOS, Web, Windows, macOS, Linux.

**Status: development build. Release readiness decision: FAIL (see docs/MMG-REMMINDLY-V3-RELEASE-READINESS-DECISION.md). Not authorised for production.**

## Features
Reminders with priority, categories, recurrence (daily/weekly/monthly/yearly, month-end and leap-day safe), local notifications, English/Arabic with RTL, light/dark theme, checksummed backup and restore, corrupt-database recovery. No account, no network.

## Build
```
flutter pub get
flutter test
flutter build web --release --no-wasm-dry-run
flutter build apk --debug
```
Android release builds need android/key.properties (never commit it). Without it the build refuses. Android needs JDK 17, Android SDK platform 37 and cmake 3.22.1, and about 4 GB RAM for release builds.

## Docs
See docs/ (16 MMG-REMMINDLY-V3-* deliverables) and documentation/standards.
Licence: MIT, see LICENSE. The MMG logo is not covered by the MIT grant unless MMG says so.
