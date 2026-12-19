---
name: repo-readme
description: Use when writing, reviewing, or updating a repository README, GitHub description, website, topics, or badges.
---

# Repository documentation

Governs `project-profile.md` fields: Identity → Project kind, License,
README & GitHub metadata.

Write for humans in clear English. Keep detailed agent instructions in `AGENTS.md`
and skills. Preserve an existing agent entry-point notice as the first README line;
template corrections must not remove it. Product documentation about AI is allowed.

Use **en dash (–)** instead of em dash (—) in public README prose. Preserve
hyphens in code, commands, filenames, URLs, and Markdown syntax. Do not use
dots or dot-like glyphs (`.`, `·`, `•`, `∙`, `⋅`) as visual separators between
links, actions, badges, or sections. Separate adjacent links with `&emsp;`;
use Markdown headings and blank lines elsewhere. Sentence periods are normal
punctuation.

## Required content

The opening README description explains the user's problem, the product's
purpose, and the result in one or two plain sentences. For apps, also state the
supported devices or user-facing platforms so readers immediately know whether
it fits them (for example, Windows PCs, Android phones, or a web browser).
Use only verified support; put detailed OS versions and architectures in Install
or Requirements. Platform compatibility is useful introductory information.
Do not put implementation
details there: programming languages, frameworks, libraries, rendering engines,
UI toolkits, or internal architecture. Keep relevant technical details in
How it works, Requirements, or Build from source. Describe a developer tool's
purpose when relevant without turning its introduction into a stack inventory.

Every download action in the header or installation section must be labeled
exactly `Download` in English or `Скачать` in a Russian README. Do not append a
version, filename, OS, architecture, "installer", or "установщик" to that label
or place a version immediately beside it. Keep versions in release badges,
release notes, or the installation variant table. Specific artifact filenames
and versioned URLs in that table are allowed; they are not the generic download
action. Put the installation action on its own line without trailing punctuation.

The demonstration action must be labeled exactly `Demo` in an English README
or `Демонстрация` in a Russian README, including Russian descriptions. Do not
leave `Demo` or use `Демо` in Russian text. Keep `&emsp;` between the download
and demonstration links, matching the navigation spacing.

- what the project does and who it is for;
- a first-use path and smallest useful example where the project can be used;
- confirmed configuration or public commands when they matter;
- useful tests, limitations, and links to deeper documentation when relevant.

Use only facts confirmed by the repository. Do not invent features or guarantees.
When multiple app versions or installable variants are offered, explain in the
user-facing installation section which one to choose. Name the OS version,
architecture, edition, or network requirement only when it changes the choice;
link the matching published downloads. If one file works both online and offline,
say so instead of presenting two versions. Use a short table when several choices
would be hard to scan in prose, and identify unverified or unpublished builds.
In all three templates, `## Install` contains `### For users` followed by
`### For developers`. When an installable release exists, begin `## Install`
with a standalone `Download` link to the latest release, even if the header
has the same link. A browser app without an installable release links to its
live site in `For users`; omit `Download` there. Keep `Requirements`,
`Testing`, and `Where things live` only when they convey useful facts; do not
pad them with routine specifications or a directory inventory.

## License

Not "pick one so GitHub stops showing a warning" — a real choice with
real consequences, same option-set-with-a-default treatment as any
other governed row.

| Option | Strengths | Weaknesses | Pick it when |
|---|---|---|---|
| **MIT** | Shortest, most permissive, most widely understood — almost no friction for anyone to use the code, including commercially | No patent grant, no copyleft protection against someone closing off derivatives | **Default** — a project with nothing specific pushing toward a stronger license |
| **Apache 2.0** | Adds an explicit patent grant (protects users from a patent claim by a contributor) — matters for anything with real patent exposure | Longer, slightly more to read | A project substantial enough that patent protection genuinely matters (less relevant for a small personal tool) |
| **GPL / AGPL** (copyleft) | Forces derivatives to stay open source — protects against a company taking the code closed-source | Real adoption friction: many companies have policies against using copyleft-licensed code at all; AGPL specifically triggers on network use (a SaaS built on AGPL code must open its own source) | A deliberate stance that derivatives must stay open — a real, stated choice, not a default |
| **Proprietary / none (private repo)** | No license needed at all — the project is private/closed-source by design | Not applicable to a public repo meant to be reused | This framework's own project-profile "Visibility: private" rows, or a product (not a library/tool) with no intent to be reused by others |

**Default: MIT** for anything public, matching this skill's existing
behavior — create `LICENSE` from `templates/LICENSE`, replacing
`{{YEAR}}` with the current year and `{{COPYRIGHT_HOLDER}}` with the
verified project owner. Keep package license metadata consistent when
present. Preserve existing licenses; do not replace them without
explicit user instruction. A private repo (per the Identity →
Visibility row) needs no `LICENSE` file at all — don't add one
reflexively.

## GitHub metadata

Keep the description short and specific. Use a small set of relevant topics and
set the website only when it is real and maintained. Add a CI badge only when the
workflow exists, a Release badge only for a public repository with releases, and
a License badge only when `LICENSE` exists — the License badge lives in the top
badge row; never repeat a license link in the footer once it's there.

For GitHub Releases with stable, unchanged asset filenames, link the release
badge and both Download actions to `/releases/latest`. Link each installer in
the platform table to `/releases/latest/download/<exact-asset-filename>`; use
the exact published filename as the label, without a version suffix. Do not
hardcode the current release version in surrounding README prose. This keeps
the README current across stable releases when the asset names and supported
platforms stay the same. Verify that `latest` resolves to the intended stable
release and that every asset URL works. GitHub excludes prereleases from
`latest`; use explicit tag and asset URLs while a prerelease is the intended
download, and update them when the intended release changes.

Below the badges, show a plain `Download` link only when a release or store
listing offers an installable artifact. Show a `Demo` link beside it only when
a working public instance can be tried; either link may appear alone. Put the
README navigation on the next line. Separate both action links and navigation
links with `&emsp;` so they have the same spacing, without middle dots or other
divider marks. Link navigation only to headings kept in the final README.

For mobile and desktop READMEs with a logo, put no Markdown rule immediately
after the h1: GitHub already draws one line under it. If the header has no
screenshots, place the description directly after the h1, with no second rule.
If screenshots are present, a rule after their row may separate them from the
description. Keep one or two desktop screenshots in the header, sized to nearly fill the README
width (`width="100%"` for one, `width="49.6%"` each for two). Up to four
portrait mobile screenshots may share the header row (`width="24.5%"` each
for four). Insert a transparent 4 × 1 px `docs/screenshot-gap.png` image
between screenshots, with `width="4" height="1" alt=""` and no spaces or line
breaks between tags. Copy it from this skill’s
`templates/screenshot-gap.png`. Check that the last image remains on the same row at GitHub's rendered README width.
Put further useful screenshots in `## Screenshots`; omit that section when
the header shows all useful screens. Check the rendered GitHub view.

Read the user's `rules/readme.md`. Resolve each requested template with
`bash <murpiano-dx>/sync.sh template --kind readme` or `--kind description`,
then read the returned file. The general, mobile, and desktop README templates
live inside this skill alongside `templates/repository-description.md`. The personal
workspace's skill templates take precedence over the distribution's copies.
Editing those files is enough; no registration or special user phrase is needed.
An explicitly requested template for the current task takes precedence.
Use [rules.md](rules.md) for details. Never overwrite user templates during an update.
Explicit setup migrates old workspace-level `templates/` files into this skill;
until then, template lookup still honors the old personal paths.

## Choose a README template

- Mobile app (Android, iOS, Flutter, React Native, KMP): use
  `templates/README-mobile.md`.
- Downloadable desktop app (Electron, Tauri, native Windows/macOS/Linux): use
  `templates/README-desktop.md`.
- Anything else, including a web app, framework, library/package, or
  descriptive page: use the general `templates/README.md`.

All three templates are bundled. For each, prefer the matching file in the
personal workspace's `skills/repo-readme/templates/` when present; otherwise
use this skill's distribution copy. `sync.sh template --kind readme` resolves
only the general template, so select a platform template by its actual path.
"Public README" describes repository visibility; it does not select the
distribution copy. Use that copy only when the user explicitly names it or
requests neutral authorship instead of the personal template's signature.
There is no automatic platform detection. For a platform template, pass
`--template <path> --project-kind app` to `check-readme`.
For multiple platform or installer choices, use a short table as in REUN's
public README: platform/version, architecture, network requirement, and a
published file link, omitting columns that do not affect the choice. Explain
which variant to choose and mark unverified builds.
Keep OS details to meaningful choices, warnings, and update behavior.
Choose Android/iOS/OS-specific content from `platform:` comments manually; the
checker validates headings, kind tags, placeholders, and footer, not platform
tags inside sections.

## Project kind

Before editing, decide the project kind. The template's `kind: ...` tags (below)
are written for four kinds — `app`, `framework`, `npm-package`, `personal-brand`
— `project-profile.md`'s own row allows three more (`library`, `landing page`,
`internal tool`); map each to the closest of the four until it earns its own
distinct tagging:

- `library` → treat as **`npm-package`** for section purposes (Install/Usage
  sections required) even when it isn't actually published to npm — the shape
  ("other code depends on this") is the same regardless of registry.
- `landing page` → treat as **`personal-brand`** (a descriptive, non-code page)
  — same "no Install/API sections" shape, for a product/company instead of a
  person.
- `internal tool` → treat as **`app`** minus anything public-facing (skip the
  Release badge, skip public install instructions aimed at outside users) —
  the internal/external distinction affects *what's shown*, not the section
  shape itself.

Ask the user only if the repository does not make it obvious.

A section in the template is tagged `kind: ...` in the comment right after its
heading. Keep the section, following its rename note if any, only for the kinds
it lists; delete the heading and its comment entirely for a kind not listed. An
untagged section is universal — keep it for every kind. The checker enforces this
when given `--project-kind`; without it, every tagged section is treated as
optional, so always pass the kind once it is known.

## Template contract

The selected template is mandatory, not inspiration. Preserve its fixed section
names and order, static text, footer, and links. Replace placeholders with facts
verified in the repository. The existing README never overrides the template.
Apply conditional instructions in the template, such as using CLI instead of API,
or dropping a section for the chosen kind. Keep the footer exactly as written.
The distribution's three templates use `Authored by <Author name>`;
replace the placeholder with the verified author or organization.
The License badge belongs in the top row only.
Depart from the contract only when the user explicitly requests the exception.
If the selected template differs from the user's stated template, resolve the
discrepancy before editing; do not silently substitute another template.

The distribution template carries no personal identity. Personal workspace
templates still take precedence through `select_template`; keep their selected
footer unchanged, including an authorship image when present.

For remote badge images, verify actual loading in the target viewer when
available. A valid URL or HTTP 200 response alone does not prove that the
preview can display it. If the viewer fails, identify its network error before
changing badge URLs; never freeze a live status in a local image.

Before completing a README change or committing, opening a PR, or publishing it,
run `bash <murpiano-dx>/sync.sh check-readme <project> --project-kind <kind>` and
fix every failure. Use `--template <path>` when the user explicitly selected
another template or when the platform rule above selects one. Also review
fixed prose, commands, links, and conditional sections manually: the checker
validates structure, footer, and remaining
placeholders, not factual accuracy. Report the selected template path, the
chosen project kind, and the validation result. Never claim template compliance
when validation fails.

Manually check the opening description for implementation details and every
generic download action for the exact localized label, with no adjacent version.
The structural checker alone does not establish compliance with these rules.
