# [Kysaro](https://github.com/murpiano/kysaro) setup

[Kysaro](https://github.com/murpiano/kysaro) is the Git linter, installed separately in each initialized project. murpiano-dx stores the
decision and verifies the setup; it does not replace the project linter.

## Setup sequence

1. Add the local development dependency with the project package manager.
2. Create or preserve `.kysaro/settings/` using the project's approved message
   and pull request rules. GitHub's default `Merge pull request ...` message is
   not a Conventional Commit: either supply a validated custom merge message,
   or explicitly retain the project's existing ignore policy for that prefix.
   Do not add a blanket ignore to projects that require checked merge messages.
3. Install the `commit-msg` hook without overwriting an existing custom hook.
4. Add `.github/workflows/kysaro.yml` to run `npx --no-install kysaro ci`.
5. Run valid and invalid message checks locally.
6. Run `bash <murpiano-dx>/sync.sh init --kysaro enabled` only after every component
   is present.
7. Add the squash-merge note below to this project's own
   `project-profile.md` → Git workflow → Merge strategy row, so it is
   visible from the project's own data, not only from this shared file.

## Rules

- Keep the dependency local to the project.
- Do not download packages during `sync.sh start` or a state-only `init`.
- Preserve existing hooks and report conflicts instead of overwriting them.
- [Kysaro](https://github.com/murpiano/kysaro) validates configured branch, message and PR conventions; the agent chooses
  meaningful names and explains the change.
- A saved `declined` decision suppresses repeated offers until the owner asks again.
- **A server-side squash/merge commit (`gh pr merge --squash`, or the
  GitHub UI's own button) is synthesized by GitHub's merge API, not by
  local `git commit` — the local `commit-msg` hook never runs on it.**
  The PR's own `kysaro` CI check only validates the commits that exist
  *before* the squash, not the squash commit that gets created after
  the merge completes; a push-triggered `kysaro` check on the base
  branch is the only thing that ever sees the real squash message, and
  by then it is already permanent history. Before calling
  `gh pr merge --squash --subject ... --body ...` (or any merge
  carrying a custom body), run `kysaro -m "<the exact composed
  subject+body>"` locally first and fix it until it exits 0 — don't
  rely on hand-wrapping line length by eye, and don't trust the PR
  check to have validated the message that will actually land.

## Kysaro 0.5 workflow checks

Use Kysaro 0.5.0 or later for branch checks, checked drafts and JSON diagnostics.
Existing message settings stay compatible. Update the project's local dependency
through its package manager only during authorized project work; do not upgrade
all connected projects during workspace synchronization.

- Before creating a task branch, run `npx --no-install kysaro branch <name>`.
  `kysaro template branch` supplies a checked example from project settings.
- Use `kysaro template commit`, `kysaro template request`, or
  `kysaro template merge` for editable message drafts. `--json` also returns
  resolved rules and allowed types/scopes. Replace the sample prose with facts.
- Checks and templates accept `--json`: read `schemaVersion`, `exitCode`,
  `results[].result.issues`, and any `error`. Exit 1 means invalid input;
  exit 2 means usage or configuration failure. Do not silently accept either.
- Opt in to automatic branch and merge-candidate CI checks by adding
  `branch.enabled: true` and `merge.enabled: true` to
  `.kysaro/settings/workflow/workflow.json`. Set `merge.method` to the project's
  approved strategy (`squash` or `merge`). Both checks default off on upgrade.
  Preserve existing policy; configure main/release/automation branch exceptions.
- Before squash, save the exact subject and body to a file and run
  `npx --no-install kysaro merge <file> --method squash`. This checks ordinary
  commit rules, not PR rules. For a merge commit use `--method merge`.
  Use `template commit` when drafting a squash message.
- Submit the same validated subject and body to the merge tool. CI checks the
  candidate formed from the PR title and body when enabled, but cannot prevent
  a later manual edit of GitHub's final message. Required status checks and
  explicit final-message validation remain necessary.

Run `kysaro init` without `--force` to add missing configuration after an upgrade;
existing files are preserved. Validate one accepted and one rejected branch,
a message, a template and the final merge message before declaring setup done.

Kysaro owns deterministic formatting checks. The author or agent owns change
intent, accurate descriptions, tests and the decision to merge. Keep personal
workflow instructions in the framework, not in Kysaro's package defaults.
