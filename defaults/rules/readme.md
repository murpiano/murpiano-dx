# README standard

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

Describe purpose, installation, usage, configuration, structure, checks, and limits.
Use confirmed facts and runnable commands. Keep agent-only instructions in
`AGENTS.md`. Add CI and Release badges only when their workflows and visibility
requirements are satisfied.

Pick the project kind first — `app`, `framework`, `npm-package`, or
`personal-brand` — and pass it to the checker as `--project-kind`. It decides
which template sections are required versus droppable; see the template's
`kind:` comments.

The selected README template is mandatory. Preserve its fixed headings and order,
static text, footer, and links. Replace placeholders with verified project facts.
Follow the template's conditional instructions, including kind-based renames and
drops. The existing README never takes precedence. Depart only on explicit user
instruction. Preserve an existing agent entry-point notice as the first line;
template corrections must not remove it. Preserve all four footer links, inside
`<sub>` and separated by ` · `, with the license link last. Do not omit the
license link unless the project is `personal-brand` and genuinely has no
`LICENSE` file. Keep unrelated development traces out of public product
documentation.

The distribution template's footer is placeholders only — fill a real identity
there only from your own workspace's template override, never by editing this
shipped default.

Run `bash <murpiano-dx>/sync.sh check-readme <project> --project-kind <kind>` and
fix every failure before completion, commit, PR, or publication. Review factual
accuracy separately.
