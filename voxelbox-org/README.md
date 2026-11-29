# voxelbox-org — July 2026 site snapshot

This directory preserves the site captured on July 4, 2026. The copy is served at
[the legacy Pages snapshot](https://voxel-box.github.io/voxelbox-org/).
For changes to the [current VoxelBox site](https://voxelbox.org/), use
[voxel-box/voxelbox.github.io](https://github.com/voxel-box/voxelbox.github.io)
and that repository's release process.

## Structure

- `index.html` — homepage: a scroll-driven "fly through the realm" journey rendered by
  the Three.js voxel scene.
- `servers.html` + one page per server (`minecraft-server.html`, `fivem-server.html`,
  `american-truck-simulator-server.html`, `beammp-server.html`, `palworld-server.html`,
  `satisfactory-server.html`, `enshrouded-server.html`).
- `3d-prints.html` — custom 3D printing service.
- Community: `community.html`, `showcase.html`, `announcements.html`, `partners.html`,
  `team.html`, `update-pings.html`.
- Support & info: `support.html`, `getting-started.html`, `rules.html`, `contact.html`,
  `about.html`, `applications.html`, `costs.html`, `terms.html`, `privacy.html`.
- Shared assets: `voxel.css` (site-wide styles), `voxel.js` (site behavior),
  `voxel-world.js` (3D voxel scene, ES module), `vendor/three.module.js` (Three.js r160),
  `logo.png`, `favicon.ico`, `social-preview.png`.

## Runtime dependencies

- **Google Fonts** (Space Grotesk, Inter) — loaded from fonts.googleapis.com.
- **Live status API** — `https://panel.voxelbox.org/vb-status/status.json` and
  `news.json` power the online/offline dots and news feed. Pages degrade gracefully
  when unreachable.
- `voxel-world.js` is an ES **module** (imports `./vendor/three.module.js`), so pages
  must be served over HTTP — `file://` will not load the 3D scene. For local preview:
  `python3 -m http.server` in this directory.

## Notes for editors

- Cache-busting query strings (`voxel.css?v=8`) and Cloudflare's email-protection
  script were stripped during capture; the contact email is JS-assembled at page load (bot-resistant)
  in `contact.html`.
- The snapshot preserves the server lineup from the capture. For current
  availability, use the [current server list](https://voxelbox.org/servers).
- Connection details (IPs/ports) are deliberately absent everywhere — join info
  lives in the Discord so it stays current and off the public record.
