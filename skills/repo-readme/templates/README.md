<!-- Preserve an existing agent entry-point notice as the first line.
     Use this general template when neither the mobile nor the downloadable
     desktop template applies. It covers apps, frameworks, packages/libraries,
     and descriptive personal or project pages.

     Choose --project-kind app|framework|npm-package|personal-brand before
     filling it. A heading tagged "kind: ..." is required only for those
     kinds; "kind: optional" means keep it only when useful. For a section
     outside the chosen kind, remove the heading and its contents. Follow
     each rename instruction and remove all template comments and placeholders.

     Default license: MIT for a public project without an existing license.
     Create LICENSE from this skill's templates/LICENSE with the verified
     year and copyright holder. Preserve an existing license.

     For an app, use the logo in the title and a screenshot only when real
     assets exist and show the product well. For other kinds, use a plain
     # <Name> heading and omit the screenshot. Keep at most two wide images
     in the header; put additional useful views in a separate section only
     when they explain something new. Translate headings together if the
     project documents itself in another language. -->

<h1><img src="docs/logo.png" width="48" valign="middle"> <Name></h1>

---

<!-- kind: app. Omit when there is no useful product screenshot. -->
<p>
  <img src="docs/screenshot-1.png" width="680" alt="<What the screenshot shows>">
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

<!-- Keep only badges backed by real files or published state:
     CI for an existing workflow, Release for a public published release,
     License for a LICENSE file. -->
[![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>?color=informational)](https://github.com/<owner>/<repo>/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

<!-- Keep Download only when a release or store listing offers something to
     install. Link to the actual download page. Keep Demo only when a working
     public instance can be tried. Omit either link when unavailable. Separate
     links with &emsp;, as in navigation; do not use dots. -->
[Download](https://github.com/<owner>/<repo>/releases/latest)&emsp;[Demo](<demo-url>)

<!-- Navigation follows the action links. Link only to headings kept below;
     separate links with em spaces, not dots. -->
[<Anchor>](#<anchor>)&emsp;[<Anchor>](#<anchor>)

## What you can do
<!-- Universal. For personal-brand, rename to "## About" and describe the
     person or project. For code projects, use the user's verbs and concrete
     limits. Keep this brief; setup steps belong in "Get started". -->

<One short paragraph describing real capabilities or purpose.>

## How it works
<!-- kind: optional. Keep for a non-obvious design decision that helps readers
     understand the product or its tradeoffs. Omit routine architecture. -->

### <Component>

<What it does, where it lives, and the relevant tradeoff.>

## Get started
<!-- kind: framework, npm-package. Optional for app when people can use a
     published or self-hosted instance; omit for a source-only app. For a
     package/library, rename to "## Install" and show the install command
     plus the smallest useful example. For a framework, show its first useful
     workflow. An app links to its live instance or released package and
     gives only the steps a user needs. Developer setup goes below.
     When several installable versions or variants are offered, explain which
     one to choose and what differs (supported platform/version, architecture,
     edition, or online/offline requirement). Say when the same file works with
     and without internet. Use a short table for several choices, link only
     published downloads, and label unverified builds. -->

<Install or access the product and complete one useful action.>

## Requirements
<!-- kind: optional. Keep only verified constraints that can prevent
     installation, use, or a key feature. State supported runtime or platform
     versions when relevant. Omit ordinary PC specifications and developer
     tools used only to build or test. One sentence is enough for one item. -->

<Only real user-facing constraints.>

## API
<!-- kind: framework, npm-package. Optional for app only if it exposes a real
     external interface. For a CLI, rename to "## CLI" and show a small help
     example. For a library/package, rename to "## Usage" and show real code.
     Internal IPC or private implementation routes do not belong here. Link
     to detailed reference docs when the interface is too large for README. -->

<Supported public commands, calls, or usage examples.>

## Develop locally
<!-- kind: app, framework, npm-package. This section is for developers:
     prerequisites, clone, dependency installation, local run/build, and the
     output location. Use commands and shell syntax confirmed by this repo.
     Keep test commands in "Testing" below. -->

Requires <verified development toolchain and version>.

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
<install dependencies>
<run or build>
```

<Where to find the running app or build output.>

## Configuration
<!-- kind: optional. Keep only settings or environment variables a developer
     or operator actually needs to change. Name defaults and effects; never
     put secret values in README. User-facing app settings may be described
     here when they need no separate guide. -->

| Setting | Default | Purpose |
|---|---|---|
| <name> | <default> | <effect> |

## Testing
<!-- kind: optional. Keep useful runnable test commands or CI checks. State
     what they verify. Omit this section if it would only say tests do not
     exist. Do not mix tests into "Develop locally". -->

```bash
<test command>
```

## Where things live
<!-- kind: optional. Keep only when the repository structure needs an
     explanation. Show non-obvious entry points and directories, not a full
     listing or paths on the user's machine. -->

```text
<dir>/
├── <entry point>   <purpose>
└── <feature>       <purpose>
```

## Rough edges
<!-- kind: app, framework, npm-package. Optional for personal-brand.
     State real limitations that affect use or contribution. No apologies,
     hypothetical problems, or repeated setup instructions. -->

- <Real limitation.>

---

<!-- Replace the name with the verified author or organization. -->
<sub>Authored by <Author name></sub>
