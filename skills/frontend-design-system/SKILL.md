---
name: frontend-design-system
description: Use when deciding whether a component should move from feature-local to a shared design-system tier, where shared components live, or how to shape a shared component's variant API. Not about design tokens themselves (frontend-styling-concept) or Storybook/component-workshop tooling (frontend-component-workshop) — this is the promotion rule and the API shape for what's promoted.
---

# Design system / shared component library

Governs `project-profile.md` fields: Frontend → Design system / shared components.

Scope: the rule for when a component stops being one feature's private
detail and becomes shared UI, where shared UI lives once promoted, and
how its API stays stable as more features start depending on it. Token
values (color, spacing, type scale) are `frontend-styling-concept`'s
job, not this skill's — a design system *consumes* those tokens, it
doesn't define new ones.

**Default:** shadcn/ui + Tailwind for new React web renderers; custom business components stay feature-local until promoted.

## Foundation: shadcn/ui for new React web renderers

Default: shadcn/ui + Tailwind for new React browser, Electron and Tauri
applications. The copied component source is owned by the project; its
runtime dependencies still need maintenance. Use
[frontend-web-styles-tailwind](../frontend-web-styles-tailwind/SKILL.md).
Preserve established stacks unless migration is requested.

| Option | Strength | Tradeoff | Use when |
|---|---|---|---|
| shadcn/ui + Tailwind | Reusable styled foundation, customizable source | Maintain copied code and dependencies | Default for new compatible React apps |
| Headless primitives + CSS Modules | Fits an existing CSS Modules system | More styling and assembly | Existing stack or explicit project requirement |
| Established component suite | Existing team conventions and coverage | Its visual and styling constraints | Project already uses it or has a concrete need |
| Native widget toolkit | Platform integration | Separate component implementation | Native renderer; share tokens and design rules |

Full applications first build tokens, reusable components and screens through
[frontend-penpot](../frontend-penpot/SKILL.md). Import only needed primitives
into the project's FSD shared UI layer. These foundational primitives may be
shared from their first actual use; the promotion threshold below applies
to custom business components. Do not import an entire speculative catalog.

## Default: feature-local until promoted, not a shared folder from day one

`frontend-component-structure` already says every component lives in
its owning feature folder. This skill adds the one exception: a
component moves to a shared tier only when it is **actually used
identically by two or more feature folders** — the classic Rule of
Three's two-strikes-you-extract variant (see `Basis`). Don't pre-build
a `src/components/` (or `src/ui/`) folder speculatively "in case
something needs sharing later" — an empty or near-empty shared folder
is exactly the premature abstraction `AGENTS.md`'s own project rules
warn against. A project with no promoted component yet records "none —
feature-local only" in its profile row, and that is the *correct*
state, not a gap to fill.

## Promoting a component

1. **Confirm it's really the same component, not a coincidence.** Two
   buttons that happen to look similar today but serve different roles
   (a destructive confirm vs. a primary submit) are not automatically
   one shared component — check whether they're expected to change
   together before merging them.
2. **Move it to the shared tier** (the project's shared UI layer, normally `src/shared/ui/<name>/`, same
   internal shape as a feature folder — co-located styles, its own
   barrel) and update both call sites to import from there instead of
   from each other's feature folder (a cross-feature deep import is
   exactly what `frontend-component-structure`'s barrel rule exists to
   prevent).
3. **Give it a closed variant API**, not an open escape hatch. Enumerate
   the actual variants/sizes as a typed union (`variant: 'primary' |
   'secondary' | 'danger'`), not a raw `className` prop that lets every
   call site reinvent its own appearance — an open style prop is how a
   shared component silently stops being shared in practice. An
   explicit **"why not just add a prop" exception** exists for truly
   generic HTML attributes (`disabled`, `aria-label`) — pass those
   through normally; the closed-API rule is about visual/behavioral
   variants, not accessibility or native attributes.
4. **Give it the accessibility baseline `frontend-accessibility`
   already states** before it has two consumers depending on it — a
   shared component's accessibility bugs multiply by every place that
   uses it, so this is not optional polish to add later.
5. **Record the promotion** in the profile's decision file
   (`decisions/design-system.md` if the move is non-obvious) — what was
   duplicated, why it's now one component, which call sites changed.

## Changing a promoted component's API later

A breaking change to a promoted component (removing a variant, changing
a required prop) is the same "changing a governed cell is a trigger"
situation `project-profile/SKILL.md` describes generally — update every
call site in the same change, don't leave one on the old shape. For a
solo/small-team project this framework does not impose a formal
semver/deprecation process (that belongs to the Level 4–5 "scaled/public
system" maturity tier most product teams never need — see `Basis`); a
dated line in the component's own decision file recording what changed
and why is enough until a project's real scale demands more.

## What this skill does not cover

Token values and naming — `frontend-styling-concept`. Component
file/folder structure mechanics and the barrel rule —
`frontend-component-structure`. The isolated dev/documentation
environment (Storybook or similar) for browsing and visually testing
these components — `frontend-component-workshop`.

## Basis (checked 2026-11-13)

- The "Rule of Three" (or its two-strikes variant used here) — extract
  shared code on the second duplication, not preemptively on the
  first guess that something *might* repeat — is long-standing,
  widely-cited refactoring guidance, not specific to design systems;
  applied here to component promotion specifically rather than
  arbitrary code reuse.
- Design-system maturity models converge on a 4–5 level ladder (UI kit →
  design library → design system → scaled system → public system) and
  explicitly note most product teams should target the middle tier
  (a documented, governed component set), with the top tier or two
  reserved for multi-product organizations — supporting "don't build
  the governed/versioned tier for a solo project":
  [Design system maturity](https://atomize.tools/blog/design-system-maturity/).
- shadcn/ui as copy-paste components owned in-repo (built on Radix, or
  Base UI in newer projects) vs. Radix UI directly vs. MUI/Ant Design's
  fully-styled, harder-to-restyle component sets: aggregated across
  multiple 2026 comparison posts, e.g.
  [shadcn/ui vs MUI vs Ant Design](https://adminlte.io/blog/shadcn-ui-vs-mui-vs-ant-design/) —
  download/star-count figures conflict between sources and are treated
  as directional only.
- Token names, component prop signatures, and slot/class names are all
  part of a shared component's public API surface, and a closed,
  intentional variant set (not an open style escape hatch) is what
  keeps that surface stable as more consumers depend on it:
  [Component API versioning for design systems](https://www.pathtoproject.com/blog/20260505-component-api-versioning-for-enterprise-design-systems.md).
