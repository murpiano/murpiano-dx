# README rules

## Project kind

Pick one of `app`, `framework`, `npm-package`, `personal-brand` before editing.
A template section tagged `kind: ...` is required for the kinds it lists and
optional (delete it and its comment) for the rest; an untagged section is
required for every kind. Pass the chosen kind to the checker as
`--project-kind` so it enforces the right set instead of treating every tagged
section as optional.

## Order

Use the selected template's section names and order. Preserve its static text,
footer, and links; fill placeholders with verified project facts. Follow explicit
conditional instructions, including kind-based renames and drops. Existing README
structure does not override the template. Only an explicit user instruction
permits a departure. Preserve any existing agent entry-point notice as the first
line. Keep the footer exactly as written in the selected template. The
distribution's templates end with `Authored by <Author name>`;
replace the placeholder with the verified author or organization. The License
badge belongs in the top row, not the footer. Preserve any selected personal
workspace override, including its image footer when present.
Keep unrelated development traces out of public product documentation.

## Identity

The distribution template carries no real identity. Do not add contact links
or other identities without evidence.

## Accuracy

Derive commands, paths, versions, and supported features from the repository.
If users can choose among multiple released versions or installer variants,
explain the choice in the user-facing installation section. State the relevant
OS/architecture/edition and whether internet changes the required file; link
only published downloads and label unverified builds. A short table is useful
for several choices. If online and offline use the same file, say so plainly.
Keep examples runnable. Do not claim automation that is not configured.

## Metadata and badges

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

For code projects, all three README templates use `## Install` with
`### For users` followed by `### For developers`. When an installable release
exists, put a standalone `Download` link to the latest release first in
`## Install`, even when the header has the same link. A browser app without an
installable release links to its live site under `For users`; omit `Download`.
For several platform, OS version, architecture, or network variants, give a
short choice table like REUN's public README, linking each published file and
marking preliminary or unverified builds.

The GitHub description states user value or primary workflow, in the template's
own words (`templates/repository-description.md`) — never a stack/library listing;
that belongs in topics, not restated in prose. GitHub always displays topics
alphabetically regardless of the order they're added in — don't try to order
them; pick a small, relevant mix of what it does (e.g. `clipboard-manager`,
`travel`) and what it's built with (language, framework, notable library,
platform/OS if relevant), only topics a user would actually search by. The CI
badge requires a working `.github/workflows/ci.yml`. The Release badge requires
a public repository and at least one published release. The License badge
requires a `LICENSE` file; it belongs in the top badge row, never the footer.
Remove stale badges.

In public README prose, use en dashes (–), not em dashes (—). Do not use dots
or dot-like glyphs as visual separators between links, actions, badges, or
sections; keep sentence periods and technical identifiers intact.

After the badge row, keep `Download` only for an available release or store
listing and `Demo` only for a working public instance. Put navigation below
them. Separate action and navigation links with `&emsp;`,
without middle dots; omit unavailable actions and navigation targets.
For code projects, all three README templates use the same navigation:
`What you can do`, `Install`, `Rough edges`. Keep platform-specific sections
in the body. A descriptive page links only to its retained headings.

For mobile and desktop apps, use the h1 line GitHub renders under the logo and
name. If there are no header screenshots, omit the screenshot `<p>` and its
following `---`; put the description directly after the h1. If there are
screenshots, a separator may follow their row. One or two desktop screenshots
may nearly fill that row (`100%` for one, `49.6%` each for
two), or up to four portrait mobile screenshots (`24.5%` each for four).
Copy `templates/screenshot-gap.png` into the project’s `docs/` directory.
Insert `<img src="docs/screenshot-gap.png" width="4" height="1" alt="">`
between screenshot tags, without ordinary spaces or line breaks. This gives
a 4 px gap in GitHub’s rendered README. Additional useful
screens belong in `## Screenshots`. Verify the rendered row fills the README
width and the navigation links have visible spacing.

## Review

Check links, headings, code fences, spelling, and `git diff --check`. Keep the
README focused on user value; put agent-only workflow in `AGENTS.md` and skills.
Run `bash <murpiano-dx>/sync.sh check-readme <project> --project-kind <kind>`
before completion, commit, PR, or publication. Use `--template <path>` for an
explicitly selected template. Fix all failures and review factual accuracy separately.

Manually check the opening description for implementation details and every
generic download action for the exact localized label, with no adjacent version.
The structural checker alone does not establish compliance with these rules.
