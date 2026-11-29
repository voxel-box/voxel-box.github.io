# Agent guide — voxel-box.github.io

Instructions for AI coding agents (and new contributors) working on this repository.

## The one-paragraph mental model

This static GitHub Pages site preserves the original VoxelBox landing page and
Hermes OS as self-contained HTML files. The July 2026 snapshot uses shared local
assets. GitHub Pages serves the root of `main` at **https://voxel-box.github.io/**
without a build step.

## Repository map

- `index.html` — original Voxelbox homepage. Sections: hero, `#servers` (seven historical
  server cards), `#rules` (per-server rule cards), `#community`. Brand palette is defined in
  `:root` CSS variables (orange `#ff8a00` on dark greys).
- `hermes/index.html` — **Hermes OS**, a browser desktop hub. Structure inside the file:
  1. **Theme engine** (top of `<style>`): one `:root[data-theme="…"]` block per theme.
  2. **Data** (top of `<script>`): `SERVERS`, `RULES`, `THEMES` constants.
  3. **App registry**: the `APPS` object — each key is an app.
  4. **Window manager**: `openApp()`, dragging, z-order, taskbar chips.
- `voxelbox-org/` — historical snapshot captured on July 4, 2026, with shared
  `voxel.css`/`voxel.js` and an HTTP-served Three.js scene. See `voxelbox-org/README.md`.
- `README.md` — human-facing overview.

## Hard rules

1. **Keep pages self-contained.** No CDNs, no external fonts/scripts/frameworks.
   Inline everything. This is deliberate — the site must work with zero dependencies.
2. **Keep historical server data consistent.** When correcting names, tags, or
   rules, update both `index.html` and the `SERVERS`/`RULES` constants in
   `hermes/index.html`. For current availability, use
   [voxelbox.org/servers](https://voxelbox.org/servers).
3. **Never publish server addresses.** No IPs, ports, hostnames, or connection
   strings anywhere in this repo — join info lives in the Discord on purpose so it
   stays current and off the public record. Point people at
   https://discord.gg/mpeZ62uEEp instead.
4. **Don't commit secrets or chat logs.** This repo is public. Access tokens,
   private conversations, and personal data must never be committed.
5. **Match the existing style.** 2-space indent, CSS variables for all colors,
   `color-mix(in srgb, var(--accent-1) N%, transparent)` for accent tints,
   vanilla JS (no TypeScript, no modules), double quotes in JS.

## How to add a theme (Hermes OS)

1. Add a `:root[data-theme="yourtheme"]` block in the `<style>` section defining the
   **complete** variable set — copy the `ember` block as a template. Required variables:
   `--accent-1`, `--accent-2`, `--bg-1`, `--bg-2`, `--bg-3`, `--text`, `--muted`,
   `--desktop` (background gradient), `--window-glass`, `--accent-ink` (text color
   used on accent-colored surfaces).
2. Add an entry to the `THEMES` array: `{ id: "yourtheme", name: "Display Name",
   colors: ["#accent", "#background"] }` — `colors` drives the gallery swatch.
3. That's it. The Themes app, terminal `theme` command, and localStorage persistence
   pick it up automatically.

## How to add an app (Hermes OS)

Add one entry to the `APPS` object:

```js
myapp: {
  title: "My App",       // window + taskbar + menu label
  glyph: "🚀",           // emoji icon used everywhere
  w: 420, h: 340,        // preferred window size (clamped to viewport)
  render() { return "<h4>…</h4>"; },     // returns the window-body HTML
  onOpen(body) { /* optional: wire up event listeners on the body element */ },
},
```

Desktop icon, start-menu entry, taskbar chip, dragging, minimize/close, and
single-instance behavior are all handled by the window manager automatically.

## Verifying changes

Open the file in any browser and click around. For automated checks, headless
Chromium via Playwright works well (load `file:///…/hermes/index.html`, wait ~2s
for the boot animation, then interact). Things worth asserting: no console errors,
theme switch updates `document.documentElement.dataset.theme` and persists across
reload, windows open/close, terminal commands respond.

## Deployment

- Work on a branch and obtain owner review on a PR to `main`. GitHub Pages publishes
  automatically after merge.
- Pages routes are [the original landing page](https://voxel-box.github.io/),
  [Hermes OS](https://voxel-box.github.io/hermes/), and
  [the July snapshot](https://voxel-box.github.io/voxelbox-org/).
- The [current VoxelBox site](https://voxelbox.org/) is maintained in
  [voxel-box/voxelbox.github.io](https://github.com/voxel-box/voxelbox.github.io).

## History / context for future sessions

- Hermes OS was first prototyped in claude.ai chats (July 2026) and rebuilt from
  scratch in this repo because chat artifacts aren't retrievable across sessions.
  This repo is now the **source of truth** — treat the code here as canonical and
  evolve it in place rather than rebuilding.
