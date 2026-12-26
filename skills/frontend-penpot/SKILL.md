---
name: frontend-penpot
description: Create and maintain Penpot mockups, token bindings, reusable components and implementation handoff for a full frontend application. Reuse an existing design system for scoped UI changes.
---

# Penpot design workflow

**Default:** Penpot mockups with bound tokens and reusable component instances before full application screen implementation.

## Trigger and boundary

For a new full application, create the Penpot design before implementing
product screens, including desktop and mobile targets. A small fix in an
existing application reuses its current system; do not redesign it or
retroactively require a full mockup project. Read the existing project
profile and design context first. Follow its recorded interaction mode.

## Design before implementation

1. Inspect available Penpot tools, the target file, connected libraries,
   tokens and existing screens. Reuse the project's file; create a new
   file only for a new application. If access or a required create operation
   is unavailable, state the exact missing capability and obtain access or
   an explicit scope adjustment. Do not claim a written plan is a saved mockup.
2. Define the key user flows, target viewports and themes. Build a reusable
   foundation: primitive and semantic tokens for colors, spacing, typography,
   radii, borders, shadows and motion. Use existing tokens before adding any.
3. For a compatible React web renderer, use the shadcn foundation from
   [frontend-design-system](../frontend-design-system/SKILL.md). Inspect any
   connected Penpot shadcn library; verify its source, variants and mapping
   to the project's code. Do not assume a third-party kit matches current code.
   If a component is missing, name the gap and resolve it in the shared system.
4. Build reusable components and their real variants/states, then assemble
   screens from instances. Cover focus, disabled, error, loading, empty and
   success states where applicable. Use Flex/Grid layouts and resizing rules
   for agreed viewports. Do not label fixed-position boards responsive.
5. Verify actual token bindings and component-instance links, not just matching
   colors or geometry. Export and inspect the screens. Preserve a named version
   before a broad edit to an existing design. Follow the recorded interaction
   mode for design review; resolve material design gaps before implementation.
6. Record the Penpot file/page/board links, component-to-code mapping, token
   authority, export format and synchronization procedure in project service
   data. Implement screens from the design, compare the running application
   at matching viewports and states, and synchronize approved changes both ways.

## Shared tokens across platforms

Choose one editable token authority: Penpot token sets or a versioned token
file compatible with its import/export. Record which direction changes flow.
Export/transform to CSS variables for web renderers and native resources for
native renderers; generated outputs are not separately edited. Verify aliases,
units, fonts, themes and unsupported token types after export. If automation
is unavailable, record a repeatable manual export and comparison procedure.
Never promise automatic live synchronization without testing it.

React in a browser, Electron or Tauri can reuse shadcn component source where
platform APIs permit. WinUI, Qt, AppKit and React Native need their own widget
implementations. They can share semantic token names, visual rules and flows,
with documented platform adaptations; they cannot import React DOM components.

## Basis (checked 2026-12-26)

- [Penpot libraries](https://help.penpot.app/user-guide/design-systems/libraries/)
- [Penpot file structure](https://help.penpot.app/mcp/design-file-structure-best-practices/)
- [shadcn introduction](https://ui.shadcn.com/docs)
- [Tauri frontend boundary](https://v2.tauri.app/start/frontend/)
