<!-- Preserve an existing agent entry-point notice as the first line.
     Default license: MIT. Create LICENSE from this skill's templates/LICENSE,
     filling year and verified copyright holder, unless one already exists.

     This template is for desktop apps: Electron, Tauri, or native
     (Windows/macOS/Linux). Always pass --template pointing at this file
     (there is no auto-detection yet), plus --project-kind app.

     Sections tagged "platform: windows", "macos" or "linux" are for that
     platform only. "platform: all" or untagged = universal: keep for every
     desktop project. Drop the tag comment once you have filled the section.

     Desktop screenshots are landscape and wide — the opposite of mobile.
     Use a fixed WIDTH, not height, and keep at most two in the header:

     <p>
       <img src="docs/screenshot-1.png" width="680">
     </p>

     One shot at width="680" is the usual answer; two side by side only if
     each still reads at width="340". If the app's value is a change it
     makes rather than a screen it shows (a converter, a hotkey utility, a
     watcher), a short GIF or MP4 of it acting is worth more than a still —
     GitHub plays both inline. Keep it under a few MB.

     If more screens are worth showing (different modes, a settings window),
     keep one in the header and move the rest to "## Screenshots" below.

     If a GitHub Release exists, put one plain-text "Download" link under
     the badges — not a shields.io button, that reads as visual noise next
     to the badge row. If the app is published to the Microsoft Store or
     Mac App Store, replace the text link with the official store badge:

     <a href="https://apps.microsoft.com/store/detail/<id>">
       <img src="https://get.microsoft.com/images/en-US%20dark.svg" height="52">
     </a>

     A project with a logo (see repo-logo) puts the logo before the name in
     the h1 tag; resize it to about 256x256 rather than linking the
     1024x1024 source. Skip the Download line entirely if nothing is
     published yet. -->

<h1><img src="docs/logo.png" width="48" valign="middle"> <Name></h1>

---

<p>
  <img src="docs/screenshot-1.png" width="680">
</p>

---

<What it does, in one sentence.> <What it is built on, in one short sentence.>

<!-- CI: keep only if .github/workflows/ci.yml exists.
     Release: keep only if GitHub releases are set up.
     License: keep only if a LICENSE file exists. -->
[![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>?color=informational)](https://github.com/<owner>/<repo>/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

<!-- Download: one plain-text link to the GitHub release, or a store badge
     (see top comment). Remove if nothing is published yet. -->
[Download](https://github.com/<owner>/<repo>/releases/latest)

<!-- Link only to headings you kept below. -->
[What you can do](#what-you-can-do) · [Install](#install) · [Requirements](#requirements) · [Rough edges](#rough-edges)

## What you can do

<!-- One paragraph, 3-6 sentences. The user's verbs: select, press, drag,
     open, drop. Mention concrete limits from the code (file sizes, formats,
     the default shortcut). Do not describe architecture here, and do not
     start with downloading — that is "Install" below. -->
<Paragraph.>

## Screenshots
<!-- kind: optional. Only when there are more screens worth showing than fit
     in the header (different modes, settings, a key dialog) — not just more
     angles of the same screen. Same <img width="..."> pattern as the header;
     drop this heading entirely if the header's shot is enough. -->

<p>
  <img src="docs/screenshot-2.png" width="680">
</p>

## How it works
<!-- kind: optional. Keep only when the architecture is non-obvious or
     technically interesting. 2-5 subsections; each names the file involved
     and states what the decision costs. What the app touches outside its own
     window goes in "System access" below, not here. -->

### <Component>

<2-4 sentences: what it does, which file owns it, any notable constraint.>

### <Another component>

<2-4 sentences.>

## Install
<!-- For people who want to run the app. Explain how to download, install,
     update, and remove it; keep developer commands in "Build from source".
     For multiple shipped OSes, use one ### heading per OS. For a single OS,
     write the instructions directly here without a redundant OS heading.

     State what to do, not what is missing. If a "Download" link already sits
     in the header, point to it instead of repeating the URL here.

     Say what to download, what the installer does (shortcut, autostart,
     install location), and how updates arrive for each shipped OS.

     If the build is unsigned, say so here — Windows shows a SmartScreen
     warning ("More info" → "Run anyway"), macOS refuses to open the app
     until it is allowed in System Settings → Privacy & Security. This is
     where people give up on a downloaded app, because nobody told them it
     was expected. Delete the line once the build is signed.

     No release yet: point to "Build from source" below. -->

<Installation and update instructions for each shipped OS.>

### Uninstall
<!-- kind: optional — drop for a portable app that is simply deleted.
     Two short things: how to remove it (the OS uninstaller entry, or
     dragging the app out of Applications), and what stays behind, with
     exact paths. Someone uninstalling is often doing it to fix something,
     and the leftover config is what the next install picks back up. -->

<One or two sentences, with exact paths.>

## Build from source

<!-- Keep clone + dependencies + build as one block — a developer runs it as
     a unit. Separate commands by host OS when they differ. Name what must be
     installed beyond the language toolchain (the
     installer builder: Inno Setup, NSIS, WiX), say where the binary and the
     installer end up, and which host OS can build which target. Where CI
     does the real release build, point at the workflow file. -->

Requires <toolchain and version>, plus <installer builder> to build the installer.

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
<install dependencies>
<build>
```

<Where the binary and the installer end up.>

## System access

<!-- Required for every desktop app. Desktop apps can use the current user's
     system access without a separate prompt for every action. Tell users
     what this app actually reads, writes, or changes and why.

     Keep the table short: one row per confirmed kind of access, such as
     input, clipboard, app data, other files, registry, network, or processes.
     Omit categories the app does not use. State when the action happens;
     do not infer access from a dependency alone. Even if the app only writes
     its own settings, include that row. Avoid vague purposes such as
     "needed for the app to work". -->

| What it touches | Why |
|---|---|
| `<confirmed input / clipboard / path / registry key / network>` | <What happens, when, and why.> |

<One sentence on what never leaves the machine, if relevant.>

## Requirements

<!-- State only requirements that can prevent installation, launch, or an
     important feature from working. Give the supported OS and minimum version.
     Add separately installed runtimes only when needed; link to the download
     and explain which feature needs them. Mention architecture, hardware, disk
     space, or administrator rights only when a real constraint exists.

     Do not list ordinary PC specifications or developer tools needed only to
     build from source. Use one sentence for a single requirement; use a table
     only when several requirements need separate explanations. -->

<Supported OS and minimum version; add only other verified constraints.>

## Settings
<!-- kind: optional. Keep when the app stores config or logs the person may
     need to find — the first question in any support exchange is "where is
     the log". Drop for an app that keeps nothing. One short list of exact
     paths, per platform if they differ. -->

| What | Where |
|---|---|
| <Settings> | `<exact path>` |
| <Log> | `<exact path>` |

## Testing

<!-- kind: optional. Keep only when there are useful test commands or CI
     checks to describe. Show commands that actually run. Drop this section
     when it would only say that automated tests do not exist. -->

```bash
<test command>
```

## Where things live
<!-- kind: optional. Keep only when the repository structure needs explanation
     for a developer. Omit for a simple or self-explanatory tree. If kept,
     show only entry points and directories whose purpose is not obvious.
     Paths on the user's machine (config, logs) belong in "Settings". -->

```text
<dir>/
├── <entry point>     <what it does>
├── <feature>         <what it owns>
└── <resources>       <what is inside>
```

<1-2 sentences on the rule that organises the tree.>

## Rough edges

<!-- Real limitations stated as facts. No apologies.
     Examples: one platform only, unsigned build, per-user autostart,
     no automated tests, a window that cannot be resized. -->
- <Real limitation.>
- <Another one.>

---

<!-- Replace the name with the verified author or organization. -->
<sub>Authored by <Author name></sub>
