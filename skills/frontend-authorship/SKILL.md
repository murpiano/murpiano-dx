---
name: frontend-authorship
description: Add or update the interactive Authored by murpiano signature in a project UI.
---

# frontend-authorship

## When to read

Read this skill whenever the user asks to add, embed, or update the
"Authored by murpiano" signature in a project — regardless of platform
(web app, Electron renderer, any HTML surface).

## Source of truth

All canonical assets live in `murpiano/murpiano-brand`:

- `logo/signature/snippet.html` — dynamic variant (default)
- `logo/signature/snippet-static.html` — static/CSS-only variant
- `logo/signature/README.md` — integration guide and palette reference

Read `BRAND.md` section 5 for brand rules (palette, text, link target).
The palette is fixed and never themed; text, icon, and link are fixed
across every project.

## Two variants

### Dynamic (default — offer this first)

`snippet.html` — interactive paw animation.

On hover: cat face turns forward, eyes open and track the cursor, the
paw reaches out and rests on the name, the name tilts, golden glow
breathes. If the cursor enters the paw's reach zone, the cat swats at
it twice per second. All motion respects `prefers-reduced-motion`.

**Always propose this variant unless the owner explicitly rules it out.**
Production reference: copycat settings screen.

### Static

`snippet-static.html` — CSS-only.

Badge lifts 2 px on hover; cat stays in idle frame. Use only when:
- inline scripts are blocked (strict CSP), or
- the host environment has no JS runtime, or
- the project owner explicitly prefers no JS.

## Integration

### Vanilla HTML

Paste the full contents of `snippet.html` (dynamic) or
`snippet-static.html` (static) directly into the page. The dynamic
script auto-initialises all `.mp-signature` elements on the page.

### React / TypeScript

1. Copy `murpianoSignature.ts` from copycat
   (`src/renderer/components/murpianoSignature.ts`) into the project.
2. Use the HTML markup and CSS from `snippet.html`, but **omit the
   `<script>` block** — the TS module replaces it.
3. Wire up the hook:

```tsx
import { useEffect, useRef } from 'react';
import { attachMurpianoSignature } from './murpianoSignature';

export function MurpianoSignature() {
  const ref = useRef<HTMLAnchorElement>(null);
  useEffect(() => {
    if (ref.current) return attachMurpianoSignature(ref.current);
  }, []);
  return (
    <span className="mp-signature-zone">
      <a ref={ref} className="mp-signature"
         href="https://github.com/murpiano"
         target="_blank" rel="noopener noreferrer"
         aria-label="Authored by murpiano — GitHub profile">
        {/* ... glow span, label, SVG from snippet.html ... */}
      </a>
    </span>
  );
}
```

The CSS from `snippet.html` can be pasted into a `.module.css` file or
a global stylesheet. Class names begin with `mp-` and are unlikely to
collide, but CSS Modules scope them safely either way.

## Placement

Placement is decided per project (not fixed by brand rules). Typical
locations: settings screen footer, about dialog, bottom corner of a
sidebar. The element must remain intact and clickable as a unit — do not
split the icon from the text or nest them in separate elements.

## Checklist

- [ ] Confirm dynamic variant is acceptable (no CSP blocker, JS available)
- [ ] Choose placement in the host UI
- [ ] Copy assets (snippet + TS module for React, or full snippet for vanilla)
- [ ] Verify palette is not overridden by host styles (`:is(:link,:visited,:hover)` rules guard this)
- [ ] Confirm the link goes to `https://github.com/murpiano`
- [ ] Smoke-test hover interaction and reduced-motion behaviour
