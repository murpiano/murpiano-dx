---
name: frontend-web-styles-tailwind
description: Style new React browser, Electron or Tauri applications with Tailwind and shadcn/ui using shared design tokens. Preserve an existing project's chosen styling system.
---

# Tailwind and shadcn styling

Implements [frontend-styling-concept](../frontend-styling-concept/SKILL.md).
Default for new React applications using a web renderer. Existing CSS Modules
projects retain [frontend-web-styles](../frontend-web-styles/SKILL.md) unless
migration is explicitly in scope. Non-React projects choose a compatible
component implementation explicitly; do not introduce React solely for shadcn.

**Default:** Tailwind + shadcn/ui using canonical semantic tokens for new React web renderers.

## Implementation contract

- Read current official installation/theming documentation for the selected
  framework and installed versions before running the CLI. Add only components
  needed by designed screens; shadcn distributes source owned by the project,
  with normal dependencies that still require updates and security maintenance.
- Apply Tailwind's baseline reset once at the entry point; do not stack
  normalize.css or another reset on it. Put token variables, theme mappings and
  base rules in one global entry; keep component-specific styling colocated
  in the component's utility classes and variant definitions.
- Map canonical semantic tokens to shadcn variables and Tailwind theme names.
  Preserve imported component scales; do not silently round library values to
  another grid. Add aliases to the project's spacing scale where appropriate.
  Token names may differ by platform; roles and mapped values must agree.
- Reuse typed component variants and existing utilities. Avoid arbitrary color,
  spacing and typography literals where the design system has a token. Scope
  exceptional CSS locally; do not add global component overrides or a second
  parallel styling system by default.
- Use explicit complete utility class names supported by the installed version's
  class detection. Verify focus, contrast and keyboard behavior after customizing
  primitives; the library does not establish application accessibility by itself.
- Complete Penpot handoff through
  [frontend-penpot](../frontend-penpot/SKILL.md). Check theme mappings and actual
  component instances in both the design and running application.

## Basis (checked 2026-12-26)

- [shadcn installation](https://ui.shadcn.com/docs/installation/manual)
- [shadcn Tailwind support](https://ui.shadcn.com/docs/tailwind-v4)
