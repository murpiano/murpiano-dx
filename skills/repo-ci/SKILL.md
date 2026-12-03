---
name: repo-ci
description: Use when setting up or reviewing a project's general CI pipeline — provider choice, stage order, caching, and workflow-security basics. Not the release-triggering workflow specifically (repo-release, which is additive on top of this) or the pre-commit hook (repo-lint-format).
---

# CI/CD pipeline

Governs `project-profile.md` fields: Infrastructure & delivery →
CI/CD provider, CI pipeline stages.

Scope: the general-purpose pipeline that gates every PR and push — not
`repo-release`'s own release-cutting workflow, which runs *in addition
to* this one after it passes, never instead of it.

## Default provider: GitHub Actions

GitHub Actions — this framework already uses it for its own CI and
every project dogfooded so far (`my-world`, `copycat`) does too; it
needs no separate account/billing setup for a GitHub-hosted repo, which
matches this framework's general "least extra infrastructure for a
solo/small-team maintainer" bias. GitLab CI/CircleCI/Jenkins are stated
alternatives for a project already hosted elsewhere, not a default
swap.

## Stage order and structure

- **On every PR**: lint, typecheck, unit/component tests — independent
  checks run in parallel jobs where they don't depend on each other's
  output, each failing fast on its own. `repo-dependency-security`'s
  own `security` job (`npm audit`) runs alongside these the same way.
  E2E tests run as their own job, typically slower, allowed to run in
  parallel with the others rather than gating them.
- **Build** is its own step, gated on the above passing via `needs:` —
  a broken build must fail here, not surface later at deploy or release
  time.
- **Deploy** only runs after a push to `main` (or a release tag) — never
  on an arbitrary PR branch — and should sit behind a `concurrency`
  group keyed to the branch/environment so two overlapping deploys to
  the same target can't race each other.
- This is the same shape `my-world` and `copycat`'s own CI already use
  (`check`/`security`/`e2e` jobs on `pull_request`, a separate
  `deploy.yml`/`release.yml` triggered only on `main`) — not a new
  convention invented here, a description of what was already built
  and dogfooded under `repo-dependency-security` and `repo-release`.

## Caching and lockfile discipline

Use the language tooling's own built-in dependency cache (`setup-node`'s
`cache: npm`, or the equivalent for another ecosystem) keyed off the
lockfile — this is already what every dogfooded project's workflow
does. CI must never modify or regenerate the lockfile; it installs from
exactly what's committed (`npm ci`, not `npm install`).

## Workflow security basics

- Pin third-party Actions to a full commit SHA (or at minimum a
  maintained major-version tag), not a mutable branch reference.
- Set the workflow's `permissions:` to the minimum the job actually
  needs (read-only by default; `contents: write` etc. only where a job
  genuinely writes back to the repo).
- Scope secrets to the environment that needs them; don't expose a
  production deploy secret to a workflow that also runs on arbitrary
  PR branches.

## Agent-trace backstop

Add `repo-cleanup`'s
[agent-trace-check.yml](../repo-cleanup/templates/agent-trace-check.yml)
to `.github/workflows/` for every project that gets CI set up here, and
make it a **required status check in branch protection** — not just
present, actually required, or a PR with a match can still be merged
manually past a red check. This is the one check in the pipeline that
exists specifically because the local pre-commit/commit-msg hooks
(`repo-cleanup`) are not a 100% barrier: they can be missing on a fresh
clone, skipped with `--no-verify`, or silently wiped by a tool like
Husky that regenerates its own hook dispatcher (see
`repo-cleanup/policy.md`, section 6). A workflow committed to the repo
and enforced server-side has none of those escape paths.

## GitHub Pages demo deployment

For projects that publish a live demo via GitHub Pages, use this workflow shape:

```yaml
permissions:
  contents: read
  pages: write
  id-token: write
  deployments: write   # required for cleanup step

concurrency:
  group: pages
  cancel-in-progress: true  # cancels a running deploy if a newer push arrives

jobs:
  cleanup:
    runs-on: ubuntu-latest
    steps:
      - name: Delete old deployments
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          ids=$(gh api "repos/${{ github.repository }}/deployments" \
            -f environment=github-pages --jq '.[].id')
          for id in $ids; do
            gh api "repos/${{ github.repository }}/deployments/$id/statuses" \
              -X POST -f state=inactive 2>/dev/null || true
            gh api "repos/${{ github.repository }}/deployments/$id" \
              -X DELETE 2>/dev/null || true
          done

  build:
    needs: cleanup
    # ... build steps, upload-pages-artifact

  deploy:
    needs: build
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/deploy-pages@v4
```

**Why:** `actions/deploy-pages` creates a new deployment record on every run;
GitHub never deletes old ones automatically. Without the `cleanup` job, the
repo's sidebar accumulates stale deployment entries indefinitely. The cleanup
runs first, deactivates then deletes all existing records for the
`github-pages` environment, leaving only the new one after deploy completes.

## What this skill does not cover

The release-cutting workflow itself (version tags, release notes,
publishing) — `repo-release`. The pre-commit hook and linter/formatter
choice — `repo-lint-format`. The dependency-vulnerability gate —
`repo-dependency-security`.

## Basis (checked 2026-11-13)

- Running lint/typecheck/tests on every PR with build and deploy gated
  separately (deploy only after merge to main, concurrency-grouped) is
  the converging pattern across multiple 2026 GitHub Actions guides;
  pinning Actions to commit SHAs, least-privilege `permissions:`, and
  scoped secrets are recurring security recommendations, though none
  of the sources found were GitHub's own official docs — verify the
  specific syntax against GitHub's current Actions documentation before
  relying on any one guide's exact YAML:
  [GitHub Actions CI/CD for Node.js, 2026](https://dev.to/axiom_agent/github-actions-cicd-for-nodejs-the-complete-2026-guide-i79),
  [GitHub Actions best practices](https://devtoollab.com/blog/github-actions-best-practices).
