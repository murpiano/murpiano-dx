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

     Up to four portrait screenshots may sit together in the header. Use a
     consistent percentage width so the four images nearly fill the README
     width on one row. Copy `screenshot-gap.png` from this template directory to
     the project’s `docs/` directory. Insert it between screenshots for
     an exact 4 px gap; check the rendered GitHub view. For example:

     <p>
       <img src="docs/screenshot-1.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-2.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-3.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-4.png" width="24.5%">
     </p>

     Put further screenshots in the optional "## Screenshots" section only
     when they show additional useful screens or modes. Do not add a rule
     between the h1 and screenshots: GitHub already draws a line under h1.
     With no header screenshots, remove the screenshot <p> and its following
     rule; put the description directly after </h1>.

     A project with a logo (see repo-logo) puts the logo before the name in
     the h1 tag. Put Download and Demo links below the badges only when their
     destinations work; see the comment beside those links. -->

<h1><img src="docs/logo.png" width="48" valign="middle"> <Name></h1>

<p>
  <img src="docs/screenshot-1.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-2.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-3.png" width="24.5%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-4.png" width="24.5%">
</p>

---

<!-- Describe the user's problem, purpose, and result in plain language.
     For apps, name supported devices or user-facing platforms immediately
     (e.g. Windows PCs, Android phones, or a browser), using verified facts.
     Detailed OS versions and architectures belong in Install or Requirements.
     No implementation details here: languages, frameworks, libraries, rendering
     engines, UI toolkits, or architecture belong in the relevant sections below.
     Download actions must be exactly Download (English) or Скачать (Russian),
     with no version beside the action and no filename, OS, architecture, or
     installer wording in its label. Versions belong in badges, release notes,
     or installation tables; versioned artifact URLs remain valid. -->
<What it does, who it serves, and (for apps) which devices or platforms it supports, in one or two sentences.>

<!-- CI: keep only if .github/workflows/ci.yml exists.
     Release: keep only if GitHub releases are set up.
     License: keep only if a LICENSE file exists. -->
[![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>?color=informational)](https://github.com/<owner>/<repo>/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

<!-- Keep Download only when a release or store listing offers an installable
     app; link to its download page. Keep Demo only for a working public
     instance people can try. Omit unavailable links. Separate with &emsp;. -->
<!-- Localize action labels: English Download / Demo; Russian Скачать / Демонстрация.
     In Russian descriptions use Демонстрация, never Demo or Демо.
     Russian action row:
     [Скачать](https://github.com/<owner>/<repo>/releases/latest)&emsp;[Демонстрация](<demo-url>) -->
[Download](https://github.com/<owner>/<repo>/releases/latest)&emsp;[Demo](<demo-url>)

<!-- Navigation follows the action links. Link only to headings kept below;
     separate links with em spaces, not dots. -->
[What you can do](#what-you-can-do)&emsp;[Install](#install)&emsp;[Permissions](#permissions)&emsp;[Rough edges](#rough-edges)

## What you can do

<!-- One paragraph, 3-6 sentences. The user's verbs: open, tap, connect, scan,
     capture, share. Mention concrete limits from the code (file sizes, counts,
     formats, network protocols). Do not describe architecture here. -->
<Paragraph.>

## Screenshots
<!-- kind: optional. Only when additional useful screens or modes do not fit
     in the header. Use the same side-by-side image pattern as the header;
     drop this heading when the header covers the useful screens. -->

<p>
  <img src="docs/screenshot-5.png" width="49.6%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-6.png" width="49.6%">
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
     When a release exists, begin this section with a standalone Markdown link
     labeled Download to the latest release or store listing, without a period.
     Use the same URL as the header. If no release exists, omit the link and
     direct users to the developer subsection. -->

<!-- Keep only when a release or store listing has an installable app. -->
[Download](https://github.com/<owner>/<repo>/releases/latest)

### For users

<!-- One or two sentences: minimum OS version, then what to tap and what to
     expect (a "allow install from this source" prompt on first sideload).
     Published to a store: link the listing instead and skip the sideload
     prompt note. Neither a store nor a release exists yet: say "Build from
     source below" and nothing more — still no apology for the absence.
     If several app versions or APK/IPA variants are offered, explain which
     download fits each supported OS version, device architecture, or edition.
     State any online/offline difference; if one file serves both, say so.
     Use a small table whenever several versions or files need a choice. Link
     only published files. Mark prerelease or unverified builds clearly. Model the
     choice table on REUN: platform/version, architecture, network need, and
     linked file; omit columns that do not change the choice. -->

<One or two sentences.>

### For developers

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
