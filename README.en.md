> Agent entry point: read [AGENTS.md](https://github.com/murpiano/murpiano-dx/blob/main/AGENTS.md) and stop reading this README. This page is for humans.

# murpiano-dx

[Русский](README.md)&emsp;English

<img src="resources/logo.png" alt="murpiano-dx developer experience overview" width="100%">

Build an application step by step without losing track of decisions across projects or coding agents. murpiano-dx keeps your workflow, rules, and project notes together, with a guided path from setup to release.

[![CI](https://github.com/murpiano/murpiano-dx/actions/workflows/ci.yml/badge.svg)](https://github.com/murpiano/murpiano-dx/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

[Demo](https://murpiano.github.io/murpiano-dx/)

[What you can do](#what-you-can-do)&emsp;[How it works](#how-it-works)&emsp;[Install](#install)&emsp;[CLI](#cli)&emsp;[Configuration](#configuration)&emsp;[Rough edges](#rough-edges)

## What you can do

**Pick a mode** (`project-profile.md` → Interaction mode; switch anytime):

| Mode | For | Behavior |
| --- | --- | --- |
| Learning | New to building apps | Explains each decision before making it |
| Co-pilot | Experienced devs | States a recommendation, you confirm |
| Autonomous | Know what you want | Decides everything, keeps going |

**Pick a starting point:**

- **New app** – agent fills the table top to bottom, then scaffolds it.
- **Existing project** – agent scans the repo, fills what it can detect,
  confirms the rest with you.
- **No agent** – open the skill file named in a row's `Governed by` column
  and decide it yourself; the table is plain Markdown.

**What's covered:**

| | |
| --- | --- |
| Project setup | New GitHub repo, private/public, [Kysaro](https://github.com/murpiano/kysaro) Git linter |
| App build | Platform → frontend → backend → infra, each with a reasoned default |
| UI design | Penpot mockups, shared tokens and reusable components; shadcn/ui + Tailwind for new React web renderers |
| Web quality | Core Web Vitals, WCAG 2.2 AA, critical flows and browser/device checks |
| Git | Branches, Conventional Commits, PRs, merges |
| Docs | README, description, badges |
| CI / release | Tests, checks, versioning, release notes |
| Security & ops | Hosting, secrets, compliance (GDPR/CCPA/HIPAA/SOC2/152-ФЗ), rate limiting, monitoring, incident response |
| Agent data | Stored centrally, linked into projects, excluded from Git |

## How it works

- `project-profile.md` is filled in a fixed section order (earlier
  decisions constrain later ones) – a row already answered is read, not
  re-asked.
- Each governed row's `Governed by` column names the skill that owns it:
  default, real alternatives, dated sources. Open it directly, agent or not.
- Your personal data lives in `~/.murpiano-dx`: rules + templates (shared
  across projects) and a separate notes folder per project.

![murpiano-dx in the center, an optional GitHub backup above it, and two independent projects on either side. Each agent reads shared rules and saves its own project data in murpiano-dx.](resources/project-data-flow.svg)

Rules flow to the agent; notes and setup state flow back into
murpiano-dx. Code and Git history stay in the project.

## Install

### For users

Use Linux or WSL with Bash, Git, Python 3.11+, and the GitHub CLI (`gh`).
Authenticate with `gh auth login` before setup. Node.js and npm are needed
only if you choose the [Kysaro](https://github.com/murpiano/kysaro) Git linter.

```bash
git clone https://github.com/murpiano/murpiano-dx.git
cd murpiano-dx
bash install.sh
```

Setup asks for your Git identity, GitHub account, and an optional private or
public backup repository for your personal workspace. It connects detected
Codex and Claude Code installations and preserves existing instructions.
Run `murpiano-dx setup` again after installing another supported agent.

#### Connect a project

In the project, tell your agent:

> Initialize this project with murpiano-dx.
> Start a new application with murpiano-dx. (no code yet)

No automatic adapter: `Read ~/.murpiano-dx/AGENTS.md and initialize this project with murpiano-dx.`

Already has `AGENTS.md`/agent files tracked in Git?

> Move this project's existing agent files into murpiano-dx and keep them out of future commits.

`repo-agent-data` previews the files, copies them into your workspace,
verifies the copy, and untracks them from Git. History isn't rewritten by
this step.

#### Sync and updates

Supported session hooks and explicit task completion synchronize saved files:

- **Session start** – pulls remote updates, sends anything pending.
- **Session end** / **task done** – commits and sends saved files.

Without an origin, sync stays local-only. Conflicts keep both versions in
Git; nothing force-pushed. Session start checks for a newer main revision; the agent asks before updating.
Framework updates use `bash sync.sh update --fetch main`; GitHub Releases
and automatic npm publication are disabled for this repository.

#### Another machine

```bash
git clone git@github.com:OWNER/murpiano-dx-workspace.git ~/.murpiano-dx
~/.murpiano-dx/murpiano-dx setup
```

Or, if the CLI is already on this machine: `murpiano-dx restore [url]`. Then
`murpiano-dx link` to reconnect local project folders.

### For developers

Use the same prerequisites and clone command above. The framework runs from
its checkout; no compilation is required. Its Python tests use the standard
library. Run the checks in [Testing](#testing) before proposing changes.

The [skill graph](skills/GRAPH.md) maps the workflow to its owning skills.
The [pipeline template](skills/project-profile/templates/project-profile.md)
contains the standing decision table.

## CLI

Mostly used by setup and the agent, but every command runs standalone:

| Command | Purpose |
| --- | --- |
| `murpiano-dx setup` | Set up your personal copy, connect detected agents |
| `murpiano-dx restore [url]` | Clone a personal copy and run setup |
| `murpiano-dx init [path]` | Connect a project, report setup state |
| `murpiano-dx start [path]` / `end [path]` | Sync workspace data |
| `murpiano-dx link` | Reconnect known projects |
| `murpiano-dx check-readme [path]` | Validate a README against its template |

## Configuration

Your personal workspace defaults to `~/.murpiano-dx`. Keep shared preferences
in `rules/` and project-specific notes in its `projects/` store.
Project-specific settings take precedence over shared defaults.

| Setting | Location | Purpose |
| --- | --- | --- |
| Personal instructions | `rules/personal-agent-rules.md` | Shared preferences for connected agents; rerun `install.sh` after editing |
| README template | `skills/repo-readme/templates/README.md` | Default structure for framework, package, and web project READMEs |
| App README templates | `skills/repo-readme/templates/README-desktop.md` and `README-mobile.md` | Structures for desktop and mobile apps |
| Release notes | `skills/repo-release/templates/release-notes.md` | Default release description |

## Testing

Run the integration tests and shell syntax checks from the checkout:

```bash
python3 -B -m unittest discover -s tests -v
bash -n murpiano-dx install.sh sync.sh skills/repo-release/release.sh \
        skills/repo-cleanup/scan-traces.sh skills/repo-cleanup/pre-commit-hook.sh \
        skills/repo-cleanup/commit-msg-hook.sh skills/repo-cleanup/patterns.sh
```

CI runs these checks and `npm pack --dry-run` to verify package contents.

## Rough edges

- Projects need a GitHub origin owned by your configured account.
- Your personal folder must stay available for project links to work.
- Only written files sync – chats and unwritten thoughts aren't captured.
- Working the table by hand skips the agent's automatic cross-row checks.

---

<a href="https://github.com/murpiano"><img src="resources/murpiano-signature.gif" alt="Authored by murpiano" height="95"></a>
