# VoxelBox Legacy Website

[VoxelBox Legacy Website](https://voxel-box.github.io/) preserves the original
game-server landing page, Hermes OS, and the July 2026 site snapshot. The current
site is [voxelbox.org](https://voxelbox.org/) and its source lives in
[voxel-box/voxelbox.github.io](https://github.com/voxel-box/voxelbox.github.io).

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The original game-server landing page with the historical server list, per-server Rules Hub, and community section. |
| `hermes/index.html` | **Hermes OS** — a browser "desktop" hub for the network: draggable windows, taskbar, start menu, and apps (Servers, Rules Hub, Notes, Terminal, About) plus a six-theme theming engine. |
| `voxelbox-org/` | A [July 4, 2026 snapshot](https://voxel-box.github.io/voxelbox-org/) of the former site, including the Three.js voxel-world scene. See its [README](voxelbox-org/README.md). |
| `AGENTS.md` | Instructions for AI coding agents working on this repo (conventions, architecture, how to extend things). |

## How it works

- **Static site.** The landing page and Hermes OS are self-contained HTML files.
  The snapshot uses shared assets and needs HTTP for its 3D scene.
- **Deployment is automatic.** GitHub Pages serves the repository root on `main`.
- **State is local.** Hermes OS stores the chosen theme and notes in the visitor's
  `localStorage`; nothing is sent anywhere.

## Historical server lineup

The original site listed Minecraft, Palworld, Satisfactory, Enshrouded, American
Truck Simulator, BeamMP, and FiveM. For current availability, visit the
[current server list](https://voxelbox.org/servers). Keep the historical names,
tags, and rules consistent between these two files when correcting the archive.

1. `index.html` — the `#servers` and `#rules` sections
2. `hermes/index.html` — the `SERVERS` and `RULES` constants at the top of the script

## Theming

Hermes OS themes are pure CSS-variable sets on `:root[data-theme="…"]`.
Available themes: `ember` (default, Voxelbox orange), `midnight`, `frost`,
`verdant`, `synthwave`, `daylight` (light mode). See `AGENTS.md` for how to add one.
