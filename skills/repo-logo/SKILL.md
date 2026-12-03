# repo-logo

## When to read

User asks to add, set up, or integrate a logo/icon for a project
("добавь логотип", "add logo", "внедри логотип", etc.).

## Two files

| File | Description | Used where |
|------|-------------|------------|
| `<name>-logo.png` | App icon — colored background + white symbol (app-store style) | Tray, Start menu, desktop shortcut, taskbar, installer icon, installer right panel, installer language-picker window |
| `<name>.png` | Full brand icon — cat + piano composition | Installer left sidebar (large image), about/splash screen |

Both files are 1024×1024 px PNG. The owner generates them using
`murpiano-brand/logo/factory/INSTRUCTIONS.md` and places them manually.

## Step 1 — Create the folder

Create `resources/logo/` at the project root if it does not exist.

Read the project name from `package.json` → `name`. Call it `<name>`.

Tell the owner:

> Created `resources/logo/`. Place two files there:
> - `<name>-logo.png` — the app icon (colored background + white symbol)
> - `<name>.png` — the full brand icon (cat + piano)
>
> Let me know when ready.

Wait for confirmation before continuing.

## Step 2 — Detect stack and show integration plan

Read `package.json` and check for:
- `electron` / `electron-builder` in dependencies
- `electron-builder.yml` / `electron-builder.json`
- `capacitor.config.ts` / `app.json` / `expo` (mobile)
- Installer scripts: `*.iss` (Inno Setup), `*.nsi` / `*.nsh` (NSIS)

Show the plan and wait for confirmation before touching any files.

## Step 3 — Implement

### Electron + electron-builder

electron-builder auto-converts 1024×1024 PNG → ICO (Windows) and ICNS (macOS).
No manual conversion needed; point all icon fields at the PNG.

In `electron-builder.yml` or the `build` section of `package.json`:

```yaml
win:
  icon: resources/logo/<name>-logo.png       # app EXE icon, Start menu, taskbar, desktop shortcut

nsis:
  installerIcon: resources/logo/<name>-logo.png        # installer window icon (title bar)
  uninstallerIcon: resources/logo/<name>-logo.png
  installerSidebar: resources/logo/<name>.png           # left sidebar (164×314, scaled automatically)
  uninstallerSidebar: resources/logo/<name>.png

mac:
  icon: resources/logo/<name>-logo.png       # .app icon, Dock

linux:
  icon: resources/logo/<name>-logo.png
```

Tray icon in the main process:
```ts
const tray = new Tray(path.join(__dirname, '../resources/logo/<name>-logo.png'))
```

### Inno Setup (`.iss`)

Inno Setup requires `.ico` for `SetupIconFile` and `.bmp` for wizard images.
Convert first:
- `resources/logo/<name>-logo.ico` — convert from PNG (use ImageMagick or online tool)
- Wizard images stay PNG, Inno Setup scales them

```ini
[Setup]
SetupIconFile=resources\logo\<name>-logo.ico
WizardImageFile=resources\logo\<name>.png        ; left sidebar (164×314)
WizardSmallImageFile=resources\logo\<name>-logo.png  ; top-right corner (55×58)
```

### NSIS standalone (`.nsi` / `.nsh`)

NSIS requires `.ico` for `MUI_ICON`. Convert first:
- `resources/logo/<name>-logo.ico`

```nsi
!define MUI_ICON "resources\logo\<name>-logo.ico"
!define MUI_UNICON "resources\logo\<name>-logo.ico"
!define MUI_WELCOMEFINISHPAGE_BITMAP "resources\logo\<name>.png"      ; left sidebar
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "resources\logo\<name>.png"
```

### Mobile (Capacitor / Expo)

For mobile, `<name>-logo.png` is the app icon source (colored background, no transparency —
required by iOS and Android).

- **Capacitor**: place `<name>-logo.png` as `resources/icon.png`, then run
  `npx @capacitor/assets generate`
- **Expo**: `app.json` → `"icon": "./resources/logo/<name>-logo.png"`

## Checklist

- [ ] `resources/logo/` created
- [ ] Owner confirmed both files are in place
- [ ] Stack detected; integration plan confirmed
- [ ] All icon fields updated in config / build files
- [ ] Tray code updated if app uses a tray icon
- [ ] `.ico` converted if using standalone NSIS or Inno Setup
- [ ] App starts without path errors after changes
