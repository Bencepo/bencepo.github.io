"""Bonanza 2.0 gallery picture: the Bonanza bar with the Loot and Spots windows (as built in Dec 2026)."""
from gen import page
from bzp_gen import ic, money, bar
import json

CSS = open('bzp.css').read() + '''
.stage{flex-direction:column;align-items:center;gap:22px}
.bzbar{display:flex;align-items:center;gap:0;padding:10px 14px 10px 10px;background:linear-gradient(180deg,#1b1610f2,#0f0c09f2);border:1px solid #3d301e;border-radius:10px;box-shadow:0 18px 50px #000a}
.bzbar .bzlg{width:34px;height:34px;border-radius:50%;margin-right:10px;box-shadow:0 0 0 1px #5a4729,0 0 18px #7fbf3f66}
.bzcell{display:flex;flex-direction:column;align-items:center;padding:0 10px;position:relative}
.bzcell+.bzcell::before{content:"";position:absolute;left:0;top:4px;bottom:4px;width:1px;background:linear-gradient(180deg,transparent,#5a4729,transparent)}
.bzcell .v{display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600;color:#f2ead8;white-space:nowrap}
.bzcell .v .ic{width:15px;height:15px;filter:drop-shadow(0 0 5px var(--icc))}
.bzcell .c{font-size:10.5px;color:#9c8f78;margin-top:3px;letter-spacing:.3px;white-space:nowrap}
.bzcell .lv{width:64px;height:3px;border-radius:2px;background:#2a2218;margin-top:4px;overflow:hidden}
.bzcell .lv i{display:block;height:100%;width:62%;background:linear-gradient(90deg,#6b55c9,#c9b8ff)}
.bzctl{display:flex;gap:6px;margin-left:12px}
.bzctl .rb{width:28px;height:28px}
.bzctl .rb.on{background:#7fbf3f;border-color:#7fbf3f}.bzctl .rb.on .ic{--icc:#10140a}
.wins{display:flex;gap:14px;align-items:flex-start}
.pct{color:#9c8f78;font-size:11.5px;margin-left:8px;min-width:30px;text-align:right;display:inline-block}
.tbl{width:100%;border-collapse:collapse;font-size:13px}
.tbl th{color:#9c8f78;font-weight:500;font-size:11px;text-align:right;padding:6px 8px;letter-spacing:.4px}
.tbl th:first-child,.tbl td:first-child{text-align:left}
.tbl td{padding:6px 8px;border-top:1px solid #2a2218;text-align:right;white-space:nowrap}
.tbl td small{display:block;color:#9c8f78;font-size:11px}
.hint{color:#9c8f78;font-size:11px;padding:7px 10px;border-top:1px solid #2a2218;display:flex;justify-content:space-between;align-items:center}
.aa{display:flex;align-items:center;gap:6px}.aa i{display:block;width:50px;height:3px;background:#2a2218;border-radius:2px;position:relative}
.aa i::after{content:"";position:absolute;left:30%;top:-3px;width:9px;height:9px;border-radius:50%;background:#7fbf3f}
'''


def cell(icon, col, val, cap, extra=''):
    return f'<div class=bzcell><div class=v>{ic(icon, col)}{val}</div>{extra}<div class=c>{cap}</div></div>'


GOLD, XP, MUT = '#edbc59', '#a98bff', '#b9ad96'
barh = ('<div class=bzbar><img class=bzlg src=img/leveltrail-256.png>'
        + cell('map', MUT, 'Murloc Streamrunners', 'respawn 18 s')
        + cell('coin', GOLD, money(18, 40), 'gold per hour')
        + cell('star', XP, '<span style="color:#c9b8ff">24.3k</span>', 'XP per hour')
        + cell('levelup', XP, '62 %', 'level 12', '<div class=lv><i></i></div>')
        + cell('skull', MUT, '212', 'kills per hour')
        + cell('clock', MUT, '<span style="color:#5fd39a">0:42</span>', 'farming')
        + f'<div class=bzctl><div class="rb on">{ic("pause")}</div><div class=rb>{ic("bag")}</div><div class=rb>{ic("map")}</div><div class=rb>{ic("gear")}</div></div></div>')

LOOT = [("#3a6", "Murloc Fin", "x14", money(0, 44, 80), 36), ("#a86", "Slimy Murloc Scale", "x22", money(0, 60, 50), 28),
        ("#36a", "Glimmering Mail Gloves", "x1", money(0, 48, 0), 17), ("#698", "Linen Cloth", "x31", money(0, 37, 20), 12),
        ("#776", "Murloc Eye", "x9", money(0, 8, 10), 4)]
QC = {"#3a6": "#1eff00", "#36a": "#0070dd", "#776": "#9d9d9d"}
loot = f'<div class=w style="width:320px">' + bar("Loot")
loot += f'<div class=row style="justify-content:space-between;padding:8px 12px"><span class=muted>Total</span><span>{money(2, 26, 40)}</span></div>'
for c, n, cnt, v, p in LOOT:
    loot += (f'<div class=row><span class=ii style="background:{c}"></span><span class=n style="color:{QC.get(c, "#f2ead8")}">{n} <span class=muted>{cnt}</span></span>'
             f'<span class=v>{v}<span class=pct>{p} %</span></span></div>')
loot += f'<div class=hint><span>Value: auction, else vendor</span><span class=aa>Aa<i></i></span></div></div>'

SP = [("Murloc Streamrunners", "Westfall · 12-14", money(18, 40), "24.3k", "212", "18 s"),
      ("Defias Smugglers", "Westfall · 13-15", money(15, 10), "21.8k", "180", "25 s"),
      ("Kobold Tunnelers", "Elwynn · 7-9", money(6, 75), "9.4k", "240", "15 s"),
      ("Gnoll Mystics", "Redridge · 18-20", money(31, 5), "38.2k", "160", "30 s")]
spots = f'<div class=w style="width:410px">' + bar("Spots")
spots += '<table class=tbl><tr><th>Spot</th><th>Gold/h</th><th>XP/h</th><th>Kills/h</th><th>Respawn</th></tr>'
for n, z, g, x, k, r in SP:
    spots += f'<tr><td>{n}<small>{z}</small></td><td>{g}</td><td style="color:#c9b8ff">{x}</td><td>{k}</td><td style="color:#5fd39a">{r}</td></tr>'
spots += f'</table><div class=hint><span>Click: map pin. Right-click: hide.</span><span class=aa>Aa<i></i></span></div></div>'

js = f'''const a=document.createElement('div');a.innerHTML={json.dumps(barh)};
const b=document.createElement('div');b.className='wins';b.innerHTML={json.dumps(loot + spots)};return [a.firstChild,b];'''
page('bz_action', 'bonanza', 'Everything in one bar', [
    ('layers', 'Pick the parts: gold, XP, level, kills, time'),
    ('target', 'Centred bar or a list, captions optional'),
    ('bag', 'Loot by value with its share in per cent'),
    ('map', 'Grinding spots only, text size in the window')],
    {'js': js, 'css': CSS}, layout='narrow')
