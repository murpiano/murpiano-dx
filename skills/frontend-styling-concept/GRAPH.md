# frontend-styling-concept — direct children

Parent overview: [../GRAPH.md](../GRAPH.md). This file lists only this
domain's direct children — nothing further down unless one of them grows
children of its own.

```mermaid
flowchart TD
    concept[frontend-styling-concept] --> web["frontend-web-styles<br/>(alternative: CSS Modules)"]
    concept --> tailwind["frontend-web-styles-tailwind (default)"]
    concept --> penpot[frontend-penpot]
    concept --> setup[frontend-project-setup]
    web -. reads .-> setup
```

## Nodes

- **`frontend-web-styles`** — implementation for browser/Electron/Tauri.
  CSS Modules alternative for established or explicitly chosen stacks.
- **`frontend-web-styles-tailwind`** — default implementation for new React
  browser/Electron/Tauri applications, using Tailwind and shadcn/ui.
- **`frontend-penpot`** — design, token and reusable-component workflow
  before full application implementation; shared platform handoff.
- **`frontend-project-setup`** — guided step-by-step setup for a new
  frontend project; applies this concept and the chosen implementation
  without re-deciding them.

No React Native / other native UI engine implementation exists yet — see
the "Mechanism per platform" table in `SKILL.md` for the planned rows.
