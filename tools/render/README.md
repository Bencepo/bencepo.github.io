Gallery pictures of the 2.0 look (media/<addon>/v2-action.jpg, v2-menu.jpg), rendered from HTML.

1. `python3 extract.py` reads section titles and controls from the addon repos (next to this repo) into /tmp/ui.json.
2. Copy `assets/ui/*.png`, `assets/icons/*-256.png`, `assets/fonts/cinzel-700.woff2` and the Bonanza radar art (radar_face, arc frames, sweep, glow as PNG) into `img/`.
3. `python3 menus.py; python3 actions.py; python3 td.py`, serve the folder on port 8766, `python3 shot.py <names>`.
