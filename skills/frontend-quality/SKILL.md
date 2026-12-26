---
name: frontend-quality
description: Establish and verify web application acceptance checks for loading, responsiveness, accessibility, browser compatibility and critical user flows before release. Scale regression checks to the change.
---

# Web application quality acceptance

Apply to every new web application and before its release. On later changes,
run affected checks; repeat the full baseline when the rendering, navigation,
shared UI or deployment materially changes. Use this with
[frontend-performance](../frontend-performance/SKILL.md),
[frontend-accessibility](../frontend-accessibility/SKILL.md) and
[frontend-testing](../frontend-testing/SKILL.md).

**Default:** required pre-release web acceptance; separate reproducible lab checks from field evidence.

## Acceptance baseline

| Area | Target | Evidence |
|---|---|---|
| Loading | LCP <= 2.5 seconds | Production-build lab baseline, then field data |
| Responsiveness | INP <= 200 milliseconds | Real interaction traces in lab; field data when available |
| Visual stability | CLS <= 0.1 | Initial load and interactive flows, then field data |
| Accessibility | WCAG 2.2 level AA | Automated scan plus manual keyboard, focus, zoom/reflow and screen-reader checks |
| Functional quality | Critical user journeys succeed | End-to-end tests with realistic data and permissions |
| Compatibility | Agreed browsers, viewports and devices work | Running application, including real target devices when available |

Core Web Vitals pass only when all three field metrics meet targets at the
75th percentile, assessed separately for mobile and desktop. No field data
means field compliance is unverified. Lighthouse's navigation performance
score and TBT are not measurements of field INP or accessibility conformance.
WCAG is a W3C standard; Core Web Vitals are Google's industry guidance.
Project budgets below are house rules, not a universal certification.

## Reproducible checks

1. Record representative routes, critical authenticated flows, expected
   data volume, target devices/browsers and network/CPU profiles. Test an
   optimized production build, not a dev server. Keep cold and warm cache
   runs separate. Use at least three consistent lab runs and record the
   median and range, tool versions, build/commit, URL and settings.
2. Use Lighthouse (or Lighthouse CI for repeatable CI runs) for navigation
   audits and browser performance traces for interactions. Default lab
   performance budget: median Lighthouse Performance >= 90 on agreed mobile
   and desktop profiles. Record bundle/network budgets per project; justify
   an exception with measured evidence and a tracked remediation.
3. Test slow responses, errors, empty results, large content, layout shifts,
   route transitions and repeated submissions. Check visible feedback and
   completion of critical actions. Record API latency separately from INP.
4. Run automated accessibility checks on representative screens and states.
   Resolve findings, then manually check keyboard operation, focus return,
   labels/errors, contrast, zoom/reflow, reduced motion and screen-reader
   announcements. No automated score alone proves WCAG conformance.
5. Put reproducible lab budgets, critical-flow tests and automated accessibility
   regressions into existing CI where feasible; see
   [repo-ci](../repo-ci/SKILL.md). Keep reports as CI artifacts or service data,
   excluding secrets and user data. Do not create product documentation merely
   to store agent audit reports.
6. After an authorized deployment, verify the real public URL and its key
   flows. Use available field data or privacy-appropriate monitoring; do not
   silently add telemetry. Record lab/field results separately. When traffic
   is insufficient, retain lab acceptance and explicitly mark field evidence
   unavailable. Report failures and untested areas; do not declare certification.

For desktop webviews, reuse applicable interaction, accessibility and visual
checks, and test the packaged runtime. Web field loading thresholds do not
replace desktop startup, memory or native integration measurements.

## Basis (checked 2026-12-26)

- [Core Web Vitals](https://web.dev/articles/vitals)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Lighthouse scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring)
