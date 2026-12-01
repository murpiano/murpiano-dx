# repo-logo

## When to read

Read this skill when:
- the user asks to add, update, or create a logo/icon for a project, or
- a new project is being initialized and needs brand assets.

## Concept

Every murpiano project uses the same visual system: the black cat sitting on
piano keys, with a round tail-tip that holds an app-specific symbol. The cat
body and the piano keys are **never redesigned**. Only the content of the tail
circle changes per project — that content is what identifies the app.

This produces two distinct assets from the same visual:

### 1. App icon (`<app-name>.png`)

The full composition: cat + piano keys + tail circle with the app symbol.
Rendered on a white background, with rounded-rectangle outer border (same
rounding as the icon-mark reference in `murpiano-brand`).

**Used for:**
- App cover / store listing banner
- Left-side image in the installer window (NSIS, Inno Setup, etc.)
- Any "about this app" splash that shows a large graphic

### 2. Logo (`<app-name>-logo.png`)

Standalone app icon: white background, app-specific symbol centered and
filling most of the frame. May include one accent color. Used everywhere
the full cat composition is too detailed at small sizes.

**Used for:**
- System tray icon
- Start menu / taskbar icon
- Desktop shortcut icon
- Right-side image in the installer window
- Installer wizard's header / initial screen
- Any small-format icon slot (16×16 through 256×256)

## Folder structure

```
logo/
  <app-name>.png          ← full cat (app icon / cover)
  <app-name>-logo.png     ← tail circle only (tray, shortcuts, installer)
  source/                 ← optional: .psd / .ai / .svg source files
    <app-name>.psd
```

Place `logo/` at the project root. If the project already has an `assets/`
or `resources/` folder with a logo, ask the owner before moving anything.

## Naming convention

Use the project's short name in lowercase with hyphens:
- `copycat.png` / `copycat-logo.png`
- `nmea2ip.png` / `nmea2ip-logo.png`
- `calibration.png` / `calibration-logo.png`

## Tail circle content

The symbol inside the circle is **provided by the owner per project**.
Before creating or updating assets, ask (or confirm from context) what goes
in the tail circle. The owner will describe it or attach a reference image.
Examples from existing projects:
- copycat: stack of overlapping documents (clipboard metaphor)
- nmea2ip: network/conversion arrows
- murpiano-dx: developer-experience symbol

The base brand (no specific app) uses the Ω (omega) symbol.

## Two-stage workflow

Logo creation is split into two stages:

### Stage 1 — Generate assets (in murpiano-brand)

The image files are produced using AI image generation, guided by:

```
murpiano-brand/logo/factory/INSTRUCTIONS.md
```

That file contains the full AI prompt templates for both outputs, visual specs,
and a checklist. Use it as the brief when generating logos for a new project.
Reference images in `factory/references/` show three existing app variants.

The owner runs Stage 1 manually or with an AI image tool and hands you the
two PNG files. Do not proceed to Stage 2 until both files are ready.

### Stage 2 — Integrate into the project (this skill)

Once the owner drops `<app>.png` and `<app>-logo.png` into the project,
follow the checklist below to wire them into the build, tray, and installer.

## Source of truth for base assets

The base template lives in `murpiano/murpiano-brand`:
- `logo/factory/murpiano-brand-original.png` — the composition template
  (cat + piano + Ω) — base for every new variant
- `logo/factory/INSTRUCTIONS.md` — Stage 1 AI generation instructions
- `logo/icon-mark/murpiano-icon-mark.png` — icon-mark reference
- `logo/icon-mark/source/murpiano-icon-mark.psd` — editable source

Read `BRAND.md` §3–4 before creating a new variant to understand the
tail-slot principle and what must never change.

## Sizes to export

| Slot | Size | File |
|---|---|---|
| App icon (cover) | 1024×1024 | `<app>.png` |
| Logo (tray / icon) | 1024×1024 | `<app>-logo.png` |
| ICO (Windows) | multi-res: 16, 32, 48, 256 | `<app>.ico` (optional) |
| ICNS (macOS) | 1024×1024 source | `<app>.icns` (optional) |

Always export at 1024×1024 as the master. Downstream tooling (Electron,
NSIS, Inno Setup) derives smaller sizes automatically. The ICO/ICNS files
are only needed if the platform-specific packager cannot derive them from
the PNG.

## Checklist

- [ ] Confirm the tail circle content with the owner (description or reference image)
- [ ] Create `logo/` at the project root
- [ ] Place `<app>.png` (full cat) and `<app>-logo.png` (circle only)
- [ ] Place source file in `logo/source/` if available
- [ ] Verify file names match the project's short name in lowercase
- [ ] Add `logo/source/*.psd` (or `.ai`) to `.gitignore` if binary source
      files should not be committed (ask the owner)
- [ ] Record the tail-circle content decision in `.agents/` notes so future
      agents know what symbol this project uses
