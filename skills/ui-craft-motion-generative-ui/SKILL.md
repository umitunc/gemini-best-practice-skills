---
name: ui-craft-motion-generative-ui
version: "1.0.0"
description: >-
  Design and engineer high-taste, anti-slop web/desktop/mobile interfaces,
  physics-accurate animations, spatial glass/editorial layouts, and inline
  Antigravity Generative UI widgets. Activate whenever building frontend UI,
  dashboards, design systems, CSS/Framer/GSAP motion, or interactive HTML artifacts.
---

# UI Craft Floor, Motion Physics & Generative UI

Default LLM frontend output gravitates toward **"AI slop"**: random purple-blue gradients, centered generic hero clichés, thick opaque borders, pill-badge soup, and sluggish `ease-in` transitions. Enforce a senior design-engineer craft floor on every interface.

## 1. Anti-Slop Visual Craft Floor (Inspired by `impeccable` & `uxiGL`)

- **Establish a Point of View First:** Pick an intentional aesthetic register (e.g., *Daylight Editorial Linear/Apple*, *Precision CAD Dark Studio*, *Warm Tactile Paper*) and lock a tight semantic token palette (`--background`, `--card`, `--foreground`, `--muted-foreground`, `--border`, `--primary`) with full Light & Dark parity.
- **Hairline & Translucent Depth:** Replace heavy solid borders with subtle hairlines (`1px solid rgba(255,255,255,0.08)` in dark / `rgba(15,23,42,0.08)` in light) and layered surface elevation rather than neon drop-shadows.
- **Typography & Optical Rhythm:** Pair geometric/grotesk UI type with `tabular-nums` (`font-variant-numeric: tabular-nums`) on every metric, timer, table, and slider readout so digits never jitter. Keep minimum legible size `>= 12px` (`text-xs`).
- **Frameless & Spatial Chrome:** On desktop/Electron/3D apps, keep top bars fixed-height (`shrink-0`), prevent control wrap/collision on narrow resize (`min-w-0`, `truncate`), and let 3D/canvas viewports breathe (`absolute inset-0`).

## 2. Motion & Gesture Engineering (Inspired by `emilkowalski/skills`)

- **Right Easing for the Right Direction:**
  - **Entrances & User-Triggered Reveals:** Always use crisp **`ease-out`** (`cubic-bezier(0.16, 1, 0.3, 1)` or spring physics) so UI responds instantly at `t=0` and settles smoothly. **Never** use `ease-in` on entering elements (feels laggy/broken).
  - **Micro-Interactions (hover, press, toggle):** `120ms - 220ms`. Modals/drawers/sheets: `220ms - 320ms`. Never exceed `400ms` on everyday productivity controls.
- **GPU-Composited Properties Only:** Animate `transform` and `opacity` (and `clip-path` sparingly). Never animate `width`, `height`, `top`, `left`, or `margin` on 60/120Hz paths.
- **Interruptibility & Accessibility:** Gestures, drawers, and tab indicators must remain interruptible mid-flight and honor `@media (prefers-reduced-motion: reduce)`.

## 3. Stress-Testing & Visual Hill-Climb Verification (`break-ui`)

Before shipping any UI:
1. **Edge-Data Stress Test:** Test empty states, loading skeletons, error banners, 80-character unbroken strings/emails, `0` vs `9,999,999` counters, and `360px` mobile width (`overflow-x` zero tolerance).
2. **Live Browser + `gemini-decision-2` Ratchet:** Open the rendered app in the `browser` subagent at desktop and mobile viewports, capture screenshots, verify zero console errors, and run the `decision-engine-triage` `--ui-ratchet` check until visual craft scores pass.

## 4. Antigravity Generative UI Widgets (`<agent-embed>`)

When rendering interactive diagrams or calculators directly in Antigravity chat:
- Use allowlisted Tailwind (`https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js`) and host semantic CSS variables (`text-[var(--foreground)]`, `bg-[var(--card)]`, `border-[var(--card-border)]`).
- Keep inline `<agent-embed>` widgets flush (`bg-transparent p-0 m-0`), single-purpose, free of `100vh`/`h-screen` self-collapsing heights, and `< 450px` tall; deliver multi-tab dashboards as standalone side-pane HTML artifacts.
