<!-- Preserve an existing agent entry-point notice as the first line.
     Default license: MIT. Create LICENSE from this skill's templates/LICENSE,
     filling year and verified copyright holder, unless one already exists.

     This template is for mobile apps: Android (Kotlin/Java/Compose),
     iOS (Swift/SwiftUI), or cross-platform (Flutter/React Native/KMP).
     Always pass --template pointing at this file (there is no auto-detection
     yet), plus --project-kind app. Select the project's Android, iOS, or
     cross-platform content manually; the checker does not enforce platform
     tags inside sections.

     Sections tagged "platform: android" or "platform: ios" are for that
     platform only; "platform: both" marks cross-platform tooling. Untagged
     content applies to every mobile project. Drop tag comments after filling.

     Screenshots are portrait and tall — do not stack more than 2-3 full-height
     ones under the header or the fold pushes all text out of view. Put 2-3
     side by side with a fixed height instead of markdown image syntax:

     <p>
       <img src="docs/screenshot-1.png" height="420">
       <img src="docs/screenshot-2.png" height="420">
     </p>

     If more screenshots are worth showing (different modes, not just angles
     of one screen), keep only 1-2 in the header and move the rest to the
     optional "## Screenshots" section below — don't cram more than 3 into
     the header row.

     If a GitHub Release exists, put one plain-text "Download" link next to
     the app name in the title row — not a shields.io badge/button, that reads
     as visual noise next to a heading. If the app is published to Google Play
     or App Store, replace the text link with official store badges instead:

     <a href="https://play.google.com/store/apps/details?id=<package>">
       <img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" height="60">
     </a>
     <a href="https://apps.apple.com/app/id<id>">
       <img src="https://developer.apple.com/app-store/marketing/guidelines/images/badge-download-on-the-app-store.svg" height="60">
     </a>

     A project with a logo (see repo-logo) puts the logo before the name in
     the h1 tag. Skip the Download line entirely if nothing is published yet. -->

<h1><img src="docs/logo.png" width="48" valign="middle"> <Name></h1>

---

<p>
  <img src="docs/screenshot-1.png" height="420">
  <img src="docs/screenshot-2.png" height="420">
</p>

---

<What it does, in one sentence.> <Built on what platform and language.>

<!-- CI: keep only if .github/workflows/ci.yml exists.
     Release: keep only if GitHub releases are set up.
     License: keep only if a LICENSE file exists. -->
[![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>?color=informational)](https://github.com/<owner>/<repo>/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

<!-- Download: one plain-text link to GitHub release, or store badges (see top comment).
     Remove if nothing is published yet. -->
[Download](https://github.com/<owner>/<repo>/releases/latest)

<!-- Link only to headings you kept below. -->
[What you can do](#what-you-can-do) · [Install](#install) · [Permissions](#permissions) · [Rough edges](#rough-edges)

## What you can do

<!-- One paragraph, 3-6 sentences. The user's verbs: open, tap, connect, scan,
     capture, share. Mention concrete limits from the code (file sizes, counts,
     formats, network protocols). Do not describe architecture here. -->
<Paragraph.>

## Screenshots
<!-- kind: optional. Only when there are more screens worth showing than fit in the
     header (different modes, settings, a key dialog) — not just more angles
     of the same screen. Same side-by-side <img height="..."> pattern as the
     header; drop this heading entirely if the header's 1-2 shots are enough. -->

<p>
  <img src="docs/screenshot-3.png" height="420">
  <img src="docs/screenshot-4.png" height="420">
</p>

## How it works
<!-- kind: optional. Keep only when the architecture is non-obvious or technically
     interesting. 2-5 subsections; each names the file or class involved. -->

### <Component>

<2-4 sentences: what it does, what class/file owns it, any notable constraint.>

### <Another component>

<2-4 sentences.>

## Install
<!-- Two different audiences, two subsections: a user who wants the app on
     their device, and a developer who wants to build it. Never merge "git
     clone + gradlew" into the install step for a regular user.

     Don't explain *why* there is no store listing — that's internal trivia,
     not something the reader needs. State what to do, not what's missing.
     If a "Download" link already sits next to the app name in the header
     (see the top comment), point to it instead of repeating the URL here. -->

### Get the app
<!-- rename to "### For users" -->

<!-- One or two sentences: minimum OS version, then what to tap and what to
     expect (a "allow install from this source" prompt on first sideload).
     Published to a store: link the listing instead and skip the sideload
     prompt note. Neither a store nor a release exists yet: say "Build from
     source below" and nothing more — still no apology for the absence. -->

<One or two sentences.>

### Build from source
<!-- rename to "### For developers" -->

<!-- Keep clone + build + install as one block — a developer runs it as a
     unit, no need to narrate each line separately. -->

<!-- platform: android -->
Requires Android Studio or the Android command-line tools with SDK API <min-sdk> or newer.

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
./gradlew assembleDebug
adb install app/build/outputs/apk/debug/app-debug.apk
```

<!-- platform: ios -->
Requires Xcode <version> and a device or simulator running iOS <min-ios> or newer.

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
open <Name>.xcodeproj   # or .xcworkspace if using CocoaPods / Swift Package Manager
```

Build and run from Xcode, or:

```bash
xcodebuild -scheme <Name> -destination 'platform=iOS Simulator,name=iPhone 16' build
```

A free Apple developer account is enough for running on a simulator. Deploying to a physical device requires a paid account or a trust override in device settings.

<!-- platform: both (Flutter / React Native / KMP) -->
<!-- Adjust the build commands for the cross-platform toolchain. -->

## Permissions

<!-- List every permission the app requests. Two columns: Permission and Why.
     Be specific — say what the app does with the data, not just "needed for X".
     Add a one-sentence privacy note at the end if the app touches sensitive data.
     If the app has a published privacy policy, link it on the last line. -->

| Permission | Why |
|---|---|
| `<PERMISSION_NAME>` | <Exact reason: what the app reads or writes and when.> |
| `<PERMISSION_NAME>` | <Exact reason.> |

<One sentence on what the app does NOT do with any data it touches, if relevant.> [Privacy policy](docs/privacy.md)

## Hardware requirements
<!-- kind: optional. Keep only when the app requires specific hardware features
     (Bluetooth, NFC, GPS, camera) that a device may not have. Delete this
     heading entirely if the app runs on any standard device. -->

| Feature | Required | Used for |
|---|---|---|
| `<Bluetooth LE>` | Yes / Optional | <what the app does with it> |
| `<GPS / Location>` | Yes / Optional | <what the app does with it> |

## Testing

<!-- Keep the commands for the platform(s) you support; delete the rest. -->

<!-- platform: android -->
```bash
./gradlew test                   # unit tests
./gradlew connectedAndroidTest   # instrumented tests (device or emulator required)
```

<!-- platform: ios -->
```bash
xcodebuild test -scheme <Name> -destination 'platform=iOS Simulator,name=iPhone 16'
```

## API
<!-- kind: optional — most mobile apps don't need this. Keep only when the app
     itself acts as a network service other software connects to (serves or
     consumes a protocol over the network), not for an app that just shows a
     UI. Example: an app that broadcasts sensor data over TCP/UDP for other
     devices to read. Delete this heading entirely otherwise. -->

<Protocol name and version, e.g. "NMEA-0183 over TCP/UDP.">

<!-- Transport, default port, line format, any modes (listen/server vs
     connect/client). Use a table if there is more than one mode. -->

| Mode | Transport | Default port | Notes |
|---|---|---|---|
| <Listen / server> | <TCP/UDP> | `<port>` | <what connects to it> |
| <Connect / client> | <TCP/UDP> | `<port>` | <what it connects to> |

## Where things live
<!-- Keep the tree shallow — only the entry points and the directories whose
     purpose is not obvious from the name. -->

```text
<!-- platform: android -->
app/src/main/java/<package>/
├── <Screen>Activity.kt   <what the screen does>
├── <Feature>.kt          <what it owns>
└── <Utility>.kt          <what it does>

<!-- platform: ios -->
Sources/<Name>/
├── <Screen>View.swift    <what the screen does>
├── <Feature>.swift       <what it owns>
└── <Utility>.swift       <what it does>
```

<1-2 sentences on the rule that organises the tree.>

## Rough edges

<!-- Real limitations stated as facts. No apologies.
     Examples: no background service, fixed baud rate, no auth, reconnect on failure. -->
- <Real limitation.>
- <Another one.>

---

<!-- Replace the name with the verified author or organization. -->
<sub>Authored by <Author name></sub>
