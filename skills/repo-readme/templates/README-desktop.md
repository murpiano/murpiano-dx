<!-- Preserve an existing agent entry-point notice as the first line.
     Default license: MIT. Create LICENSE from this skill's templates/LICENSE,
     filling year and verified copyright holder, unless one already exists.

     This template is for desktop apps: Electron, Tauri, or native
     (Windows/macOS/Linux). Always pass --template pointing at this file
     (there is no auto-detection yet), plus --project-kind app.

     Sections tagged "platform: windows", "macos" or "linux" are for that
     platform only. "platform: all" or untagged = universal: keep for every
     desktop project. Drop the tag comment once you have filled the section.

     Put one or two desktop screenshots in the header. Fill the README width:
     one image uses width="100%"; two side by side use width="49.6%" each.
     Copy `screenshot-gap.png` from this template directory to the project’s
     `docs/` directory. Insert it between screenshots for a 4 px gap.
     Keep additional useful screens in "## Screenshots" below.

     <p>
       <img src="docs/screenshot-1.png" width="100%">
     </p>

     For two screenshots, use this row instead:

     <p>
       <img src="docs/screenshot-1.png" width="49.6%"><img src="docs/screenshot-gap.png" width="4" height="1" alt=""><img src="docs/screenshot-2.png" width="49.6%">
     </p>

     Use two side by side only if each still reads at half the README width.
     If the app's value is a change it
     makes rather than a screen it shows (a converter, a hotkey utility, a
     watcher), a short GIF or MP4 of it acting is worth more than a still —
     GitHub plays both inline. Keep it under a few MB.

     Do not add a rule between the h1 and screenshots: GitHub already draws
     one under h1. Keep the rule after the screenshot row only when that row
     exists. With no screenshots, remove the entire screenshot <p> and the
     following rule; put the description directly after </h1>.

     A project with a logo (see repo-logo) puts the logo before the name in
     the h1 tag; resize it to about 256x256 rather than linking the
     1024x1024 source. Put Download and Demo links below the badges only when
     their destinations work; see the comment beside those links. -->

<h1><img src="docs/logo.png" width="48" valign="middle"> <Name></h1>

<p>
  <img src="docs/screenshot-1.png" width="100%">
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
[What you can do](#what-you-can-do)&emsp;[Install](#install)&emsp;[Requirements](#requirements)&emsp;[Rough edges](#rough-edges)

## What you can do

<!-- One paragraph, 3-6 sentences. The user's verbs: select, press, drag,
     open, drop. Mention concrete limits from the code (file sizes, formats,
     the default shortcut). Do not describe architecture here, and do not
     start with downloading — that is "Install" below. -->
<Paragraph.>

## Screenshots
<!-- kind: optional. Only when there are more screens worth showing than fit
     in the header (different modes, settings, a key dialog) — not just more
     angles of the same screen. Fill the available width here too;
     renumber this image when using two screenshots in the header;
     drop this heading entirely if the header's shot is enough. -->

<p>
  <img src="docs/screenshot-2.png" width="100%">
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
<!-- When a release exists, begin this section with a standalone Markdown link
     labeled Download to the latest release or store listing, without a period.
     Use the same URL as the header. If no release exists, omit the link and
     direct users to the developer subsection. -->

<!-- Keep only when a release or store listing has an installable app. -->
[Download](https://github.com/<owner>/<repo>/releases/latest)

### For users
<!-- Explain how to download, install, update, and remove the app. Keep
     developer commands in the subsection below. For multiple shipped OSes,
     use a compact table; for one OS, write directly without a redundant OS
     heading.

     Keep each OS paragraph short. Include only choices or warnings that affect
     installation and how updates arrive. Do not explain routine installer steps.

     If several versions or installer files are offered, explain which one to
     choose for each supported OS version and architecture. State whether online
     and offline installation use different files; if the same file works for
     both, say so. When several versions or files exist, use a compact table
     like REUN's with platform/version,
     architecture, network need, and linked file; omit columns that do not
     change the choice. Link published files and label prerelease or unverified
     builds honestly.

     If the build is unsigned, say so here — Windows shows a SmartScreen
     warning ("More info" → "Run anyway"), macOS refuses to open the app
     until it is allowed in System Settings → Privacy & Security. This is
     where people give up on a downloaded app, because nobody told them it
     was expected. Delete the line once the build is signed.

     No release yet: point to "For developers" below. -->

<Installation and update instructions for each shipped OS.>

<!-- For an installed app, add removal instructions here. Drop for a portable
     app that is simply deleted.
     Two short things: how to remove it (the OS uninstaller entry, or
     dragging the app out of Applications), and what stays behind, with
     exact paths. Someone uninstalling is often doing it to fix something,
     and the leftover config is what the next install picks back up. -->

<One or two sentences, with exact paths.>

### For developers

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
