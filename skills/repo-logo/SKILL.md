# repo-logo

## When to read

User asks to add, set up, or integrate a logo/icon for a project
("добавь логотип", "add logo", "set up logo", "внедри логотип", etc.).

## Concept

Every murpiano project uses two logo files:

| File | Role |
|------|------|
| `<name>.png` | Full brand icon — the product's face. Left panel of installer, mobile app icon, about screen. |
| `<name-logo>.png` | Round logo — used everywhere small: desktop shortcut, Start menu, system tray, right panel of installer, installer's initial language-selection window. |

The owner generates these two files using the factory workflow
(`murpiano-brand/logo/factory/INSTRUCTIONS.md`) and places them in the project manually.
The agent's job is to tell the owner where to put them and wire them into the right places in the code.

## Step 1 — Create the folder

Create `resources/logo/` at the project root if it does not exist.

Determine the project's short name (from `package.json` → `name`, or ask the owner).
Call it `<name>`.

Tell the owner:

> I created `resources/logo/`. Place two files there:
> - `<name>.png` — the full brand icon (cat + piano composition)
> - `<name-logo>.png` — the round logo (the tail circle symbol on white background)
>
> Let me know when the files are ready.

Wait for confirmation before continuing.

## Step 2 — Detect project type and plan integration

Once the owner confirms the files are in place, detect the stack by reading:
- `package.json` — `main`, `build`, dependencies (look for `electron`, `electron-builder`, `capacitor`, `react-native`, etc.)
- Presence of `electron-builder.yml` / `electron-builder.json`
- Presence of `capacitor.config.ts` / `app.json` (React Native / Expo)
- Presence of installer scripts (`*.iss`, `*.nsi`, `*.nsh`)

Based on what you find, list the integration points and ask the owner to confirm:

> Here's where I'll integrate the logo files. Confirm and I'll implement:
>
> **`<name>.png`** (full icon):
> - [list detected uses, e.g. electron-builder `win.icon`, installer left panel, etc.]
>
> **`<name-logo>.png`** (round logo):
> - [list detected uses, e.g. tray icon, installer right panel, language window, desktop shortcut, Start menu]
>
> Anything to add or skip?

## Step 3 — Implement

After confirmation, wire up each integration point. Common cases:

### Electron + electron-builder

`electron-builder.yml` / config in `package.json`:
```yaml
win:
  icon: resources/logo/<name-logo>.png   # tray, Start menu, desktop shortcut
nsis:
  installerIcon: resources/logo/<name-logo>.png      # installer initial window (language picker)
  installerHeaderIcon: resources/logo/<name-logo>.png
  installerSidebar: resources/logo/<name>.png         # installer left panel
  uninstallerSidebar: resources/logo/<name>.png
```

Tray in main process (if app uses a tray icon):
```ts
const tray = new Tray(path.join(__dirname, '../resources/logo/<name-logo>.png'))
```

### NSIS (`.nsi` / `.nsh`)

```nsi
!define MUI_ICON "resources\logo\<name-logo>.png"
!define MUI_WELCOMEFINISHPAGE_BITMAP "resources\logo\<name>.png"
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "resources\logo\<name>.png"
```

### Inno Setup (`.iss`)

```ini
[Setup]
SetupIconFile=resources\logo\<name-logo>.png
WizardImageFile=resources\logo\<name>.png
WizardSmallImageFile=resources\logo\<name-logo>.png
```

### Mobile (Capacitor / React Native / Expo)

For mobile, `<name>.png` is the app icon source. Point the platform's icon tool at it:
- Capacitor: `capacitor.config.ts` → `appId`, then run `npx @capacitor/assets generate --iconBackgroundColor '#ffffff' --iconBackgroundColorDark '#ffffff'` with `resources/logo/<name>.png` as source.
- Expo: `app.json` → `"icon": "./resources/logo/<name>.png"`

## Checklist

- [ ] `resources/logo/` created
- [ ] Owner told the expected file names; files confirmed present
- [ ] Project type detected
- [ ] Integration plan shown and confirmed by owner
- [ ] Each integration point implemented
- [ ] Build tested locally if possible (at minimum: check that the app starts without path errors)
