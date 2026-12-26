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

- `logo/signature/snippet-static.html` — static/CSS-only variant
- `logo/signature/snippet-loop.html` — autonomous GIF-style loop in HTML/CSS/SVG/JS
- `logo/signature/snippet-touch.html` — scroll- and tap-driven variant
- `logo/signature/snippet.html` — hover and cursor-driven variant
- `logo/signature/README.md` — integration guide and palette reference

Read `BRAND.md` section 5 for brand rules (palette, text, link target).
The palette is fixed and never themed; text, icon, and link are fixed
across every project.

## Four HTML variants

Choose by input surface and intended motion. Do not silently substitute the
animated GIF for `snippet-loop.html`: the Loop variant is executable markup.

### Static

`snippet-static.html` — CSS-only. The cat stays idle and the badge lifts 2 px
on hover. Use when inline scripts are blocked, no JS runtime is available,
or the owner requests no animated behavior.

### Loop

`snippet-loop.html` — self-contained, responsive HTML/CSS/SVG/JS. Once fully
visible, it holds the static pose for one second, then wakes, smoothly raises
its paw from the tucked pose onto the name, and gradually lights its eyes.
It then repeats the 4.4-second signature GIF rhythm without loading the GIF.
The name tips, the black paw follows, and the eyes and plaque's inner edge
glow. Click or tap runs three paw swats with three progressive eye
enlargements, then opens the GitHub link. Enter activates the link; Space
pauses or resumes the loop.
Reduced motion shows a still badge and opens the link immediately.

### Touch

`snippet-touch.html` — for mobile/tablet surfaces without hover. Once fully
visible, the cat wakes after one second; the paw rises smoothly onto the name
over 800 ms and the inner glow breathes. A tap runs three swats with
progressively larger eyes,
then opens the link after about two seconds. Scrolling out and back replays
the entrance. Respect `prefers-reduced-motion`.

### Desktop / pointer

`snippet.html` — interactive paw animation.

On hover: cat face turns forward, eyes open and track the cursor, the
paw rises smoothly onto the name over 800 ms, the name tilts, and golden glow
breathes inside the plaque. If the cursor enters the paw's reach zone,
the cat swats at it twice per second. All motion respects
`prefers-reduced-motion`.

Use this as the default on pointer devices when no other variant is requested.
Production reference: copycat settings screen. The glow remains inside the
rounded plaque, without white gaps at its corners.

## Integration

### Vanilla HTML

Paste one complete snippet into the page. Each animated snippet contains its
own initialising script; the static snippet has no script. Keep the markup,
CSS, SVG, and script of the chosen variant together.

### React / TypeScript

For the Desktop/pointer variant only:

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

For Touch or Loop in React, embed the chosen snippet's own behavior or port
its script explicitly. The Desktop TypeScript module does not implement
the Touch entrance or the autonomous Loop.

## Placement

Placement is decided per project (not fixed by brand rules). Typical
locations: settings screen footer, about dialog, bottom corner of a
sidebar. The element must remain intact and clickable as a unit — do not
split the icon from the text or nest them in separate elements.

## Checklist

- [ ] Choose Static, Loop, Touch, or Desktop for the actual input surface
- [ ] Confirm scripts are allowed for Loop, Touch, or Desktop
- [ ] Choose placement in the host UI
- [ ] Copy the complete snippet, or the Desktop snippet and its React TS module
- [ ] Verify palette is not overridden by host styles (`:is(:link,:visited,:hover)` rules guard this)
- [ ] Confirm the link goes to `https://github.com/murpiano`
- [ ] Smoke-test the chosen interaction, link timing, and reduced motion
