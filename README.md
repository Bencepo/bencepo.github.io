# bencepo.github.io

Web pages for Bencepo's World of Warcraft: Forever addons.

- [Home](https://bencepo.github.io/): all addons, filtered by purpose.
- [Videos](https://bencepo.github.io/videos/), [Feedback](https://bencepo.github.io/feedback/), [Support](https://bencepo.github.io/support/), [About](https://bencepo.github.io/about/).
- One folder per addon (`/bonanza/`, `/vendorfloor/`, `/procflare/` and so on) with an overview and the pages `features/`, `demo/`, `settings/` and `changelog/`. Keys 1 to 9 and 0 switch between the addons.
- `/leveltrail/` and `/vendorfloor/ledger/` were viewers for addon exports until January 2027. They are short notes now, because released versions still send players there.

Old links to sections (`/#community`, `/#videos`, `/procflare/#changelog`) lead to the new pages.

All pages run entirely in the browser; nothing is uploaded.

## Structure

- `assets/site.css`, `assets/site.js`: shared design and helpers (toasts, number keys, old links).
- `assets/feedback.js`: script of the feedback page.
- `assets/icons/`: addon icons (64, 128, 256 px). `assets/fonts/`: Cinzel (SIL Open Font License).
- `media/<addon>/stage.webp` (picture on the overview) and `menu.webp` (settings window), cut from `v2-action.jpg` and `v2-menu.jpg`.
- `tools/build.py`: generates every page. A new addon is one entry in `ADDONS` and one `addon_pages(...)` call; `pending=True` leaves out the CurseForge links until the project is approved.
- `tools/changelogs/<addon>.md`: copy of each addon's `CHANGELOG.md`.

After an addon release: copy its `CHANGELOG.md` to `tools/changelogs/`, run `python3 tools/build.py`, commit and push.

Copyright (c) 2026 Bencepo. All rights reserved. Source is visible for hosting only; no licence to copy, modify or redistribute is granted.
