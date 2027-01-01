# bencepo.github.io

Web pages for Bencepo's World of Warcraft: Forever addons.

- [Home](https://bencepo.github.io/): a game screen where every addon can be switched on and off.
- [Addons](https://bencepo.github.io/addons/), [Sets](https://bencepo.github.io/set/) (pick addons and share them as a link, such as `/set/#vendorfloor,bonanza`), [Import](https://bencepo.github.io/import/), [Videos](https://bencepo.github.io/videos/), [Feedback](https://bencepo.github.io/feedback/), [About](https://bencepo.github.io/about/).
- One folder per addon (`/bonanza/`, `/vendorfloor/`, `/procflare/` and so on) with an overview and the pages `features/`, `demo/`, `settings/` and `changelog/`. Keys 1 to 9 switch between the addons.
- Run viewer for Bonanza exports: [leveltrail](https://bencepo.github.io/leveltrail/). Ledger viewer for VendorFloor exports: [vendorfloor/ledger](https://bencepo.github.io/vendorfloor/ledger/).

Old links to sections (`/#import`, `/#community`, `/procflare/#changelog`) lead to the new pages.

All pages run entirely in the browser; nothing is uploaded.

## Structure

- `assets/site.css`, `assets/site.js`: shared design and helpers (import hand-off between pages, toasts, number keys, old links).
- `assets/home.js`, `set.js`, `import.js`, `feedback.js`: one script per interactive page.
- `assets/icons/`: addon icons (64, 128, 256 px). `assets/fonts/`: Cinzel (SIL Open Font License).
- `media/<addon>/stage.webp` (picture on the overview) and `menu.webp` (settings window), cut from `v2-action.jpg` and `v2-menu.jpg`.
- `tools/build.py`: generates every page except the two viewers; there it refreshes header, footer, version and changelog (between the `<!--@...-->` markers). A new addon is one entry in `ADDONS`, its place in `TREE` and one `addon_pages(...)` call.
- `tools/changelogs/<addon>.md`: copy of each addon's `CHANGELOG.md`.

After an addon release: copy its `CHANGELOG.md` to `tools/changelogs/`, run `python3 tools/build.py`, commit and push.

The run viewer (folder `leveltrail/`) and the ledger page (`vendorfloor/ledger/`) are edited here directly; the addon repos keep a copy in `web/index.html`.

Copyright (c) 2026 Bencepo. All rights reserved. Source is visible for hosting only; no licence to copy, modify or redistribute is granted.
