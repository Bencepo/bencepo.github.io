from gen import *
I=lambda n,c='var(--accent)',s=16: f'<span class=ic style="--i:url(img/{n}.png);--icc:{c};width:{s}px;height:{s}px"></span>'
def coins(g,s,c=None):
    out=''
    for v,col in ((g,'#e8c35a'),(s,'#c9ccd3'),(c,'#c47a45')):
        if v is None: continue
        out+=f'<b style="color:#f2ead8">{v}</b><i class=coin style="background:radial-gradient(circle at 35% 30%,#fff8,{col} 45%,#5a4020)"></i>'
    return f'<span class=coins>{out}</span>'
COMMON_CSS='''.coins{display:inline-flex;align-items:center;gap:3px}.coins b{font-weight:600}.coin{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:4px}
.itm{width:34px;height:34px;border-radius:4px;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #0008}'''
def itm(icon,c1,c2,size=34,border='#0008'):
    return f'<span class=itm style="width:{size}px;height:{size}px;background:linear-gradient(135deg,{c1},{c2});box-shadow:inset 0 0 0 1px {border}">{I(icon,"#fff",int(size*0.5))}</span>'
def html(s): return json.dumps(s)

# ---------------- TrinketDock in action
td_css=COMMON_CSS+'''.dockwrap{position:relative;width:420px;height:520px;transform:scale(1.25)}
.dock{position:absolute;bottom:40px;left:50%;transform:translateX(-50%);display:flex;gap:6px;padding:7px;border-radius:30px;background:#0a0807e6;border:1px solid #3d301e}
.tb{width:52px;height:52px;border-radius:14px;position:relative;overflow:hidden;box-shadow:0 0 0 1px #3d301e}
.tb .cd{position:absolute;inset:0;background:conic-gradient(#000a 0 62%,transparent 62%);display:grid;place-items:center;font-weight:700;font-size:15px;color:#fff;text-shadow:0 1px 2px #000}
.tb.hl{box-shadow:0 0 0 2px var(--accent),0 0 18px var(--accent)}
.fly{position:absolute;bottom:118px;left:50%;transform:translateX(-50%);display:grid;grid-template-columns:repeat(3,46px);gap:6px}
.fly .tb{width:46px;height:46px;border-radius:12px}
.q{position:absolute;right:-4px;bottom:-4px;width:20px;height:20px;border-radius:6px;background:#ffd100;display:grid;place-items:center}
.tip{position:absolute;left:190px;bottom:250px;width:220px;background:#0a0807f2;border:1px solid #3d301e;border-radius:6px;padding:10px 12px;font-size:13px;line-height:1.45}
.tip b{color:#a335ee}'''
def tb(icon,c1,c2,extra='',cls=''):
    return f'<div class="tb {cls}" style="background:linear-gradient(135deg,{c1},{c2});display:grid;place-items:center">{I(icon,"#fff",24)}{extra}</div>'
fly=''.join(tb(*a) for a in [('sparkle','#7b3fd1','#2a1450'),('flame','#d1572a','#4a160a'),('star','#c9a23a','#4a3510'),('droplet','#2a7bd1','#0a2a4a'),('pulse','#2ab38a','#0a3a2a'),('target','#d12a4a','#4a0a16')])
dock=tb('sparkle','#7b3fd1','#2a1450','<div class=cd>1:12</div>')+tb('flame','#d1572a','#4a160a','<div class=q>'+I('hourglass','#120e09',12)+'</div>','hl')
td_js=f'''const d=document.createElement('div');d.className='dockwrap';
d.innerHTML={html(f'<div class=fly>{fly}</div><div class=dock>{dock}</div><div class=tip><b>Talisman of Ephemeral Power</b><br><span style="color:#9c8f78">Left-click: top slot<br>Right-click: bottom slot<br>In combat: queued, swapped right after</span></div>')};return [d];'''
page('td_action','trinketdock','Two buttons and a flyout',[('grid','Use both trinkets, by click or key'),('export','Hover to swap from your bags'),('hourglass','Queued in combat, swapped right after'),('layers','Nothing runs in the background')],{'js':td_js,'css':td_css})

# ---------------- Bonanza: the three small cards
bz_css=COMMON_CSS+'''.radar{width:200px;height:200px;position:relative}
.radar img{position:absolute;inset:0;width:100%;height:100%}
.radar .glow{inset:-30%;width:160%;height:160%;mix-blend-mode:screen;opacity:.35;filter:hue-rotate(0deg)}
.radar .arc{filter:drop-shadow(0 0 6px currentColor)}
.radar .mid{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-size:16px}
.radar .mid small{color:#9c8f78;font-size:12px}
.lbl{text-align:center;color:#9c8f78;margin-top:14px;font-size:14px;letter-spacing:.5px}
.simple{width:270px;background:#110e0b;border:1px solid #3d301e;border-radius:6px;padding:12px;box-shadow:0 20px 50px #0009}
.simple .h{display:flex;justify-content:center;align-items:center;gap:8px;font-size:13px;margin-bottom:10px}
.simple .h img{width:20px;height:20px;border-radius:50%}
.pills{display:grid;grid-template-columns:1fr 1fr;gap:8px}.pill{height:34px;background:#1e1912;border:1px solid #3d301e;display:flex;align-items:center;justify-content:center;gap:6px;position:relative;font-size:14px}
.pill::before{content:"";position:absolute;left:0;top:0;bottom:0;width:2px;background:var(--c)}
.col{display:flex;flex-direction:column;align-items:center}'''
def tint(src,color):
    return f'<span class=arc style="position:absolute;inset:0;background:{color};-webkit-mask:url(img/{src}.png) center/contain no-repeat;mask:url(img/{src}.png) center/contain no-repeat;color:{color}"></span>'
def radar(sq):
    s='_sq' if sq else ''; a='arcsq' if sq else 'arc'
    return (f'<div class=col><div class=radar><img class=glow src=img/glow.png style="opacity:.25">'
            f'<img src=img/radar_face{s}.png>{tint(a+"_outer","#e8c35a")}{tint(a+"_inner","#a98bff")}'
            f'<img src=img/sweep.png style="inset:3%;width:94%;height:94%;opacity:.45;transform:rotate(40deg);filter:sepia(1) saturate(3) hue-rotate(40deg)">'
            f'<div class=mid><span style="margin-bottom:6px">{I("flame","#5fd39a",18)}</span>{coins(18,40)}<span style="color:#c9b8ff">24.3k XP</span><small>per hour</small></div></div>'
            f'<div class=lbl>{"Radar, square" if sq else "Radar, round"}</div></div>')
simple=(f'<div class=col><div class=simple><div class=h><img src=img/leveltrail-256.png>Murloc Streamrunners · lvl 12</div>'
        f'<div class=pills><div class=pill style="--c:#e8c35a">{I("coin","#e8c35a",14)}{coins(1,56)}</div><div class=pill style="--c:#a98bff">{I("star","#a98bff",14)}24.3k</div></div></div><div class=lbl>Simple</div></div>')
bz_js=f'''const d=document.createElement('div');d.style.cssText='display:flex;gap:22px;align-items:center';d.innerHTML={html(radar(False)+radar(True)+simple)};return [d];'''
page('bz_action','bonanza','Gold and XP per hour, at a glance',[('coin','Outer ring: gold per hour in coin colours'),('star','Inner ring: the way to the next level'),('flame','Hyperspawns marked, respawn on hover'),('gear','Every part can be switched off or recoloured')],{'js':bz_js,'css':bz_css},layout='narrow')

# ---------------- VendorFloor main window (AH tab, layout A)
vf_css=COMMON_CSS+'''.vf{width:640px;padding-bottom:12px}
.vfh{display:flex;align-items:center;justify-content:center;gap:10px;height:54px;border-bottom:1px solid #3d301e;font-family:Cinzel;font-size:19px;letter-spacing:1.5px;position:relative}
.vfh img{width:30px;height:30px;border-radius:50%}
.vfh .rbtn{position:absolute;right:12px;top:12px}
.trow{display:flex;justify-content:center;gap:6px;margin:10px 12px 0}
.tb2{display:flex;align-items:center;gap:6px;height:28px;padding:0 12px;background:#1e1912;border:1px solid #3d301e;border-radius:4px;font-size:12.5px;color:#9c8f78}
.tb2.on{color:#f2ead8;border-color:var(--accent);box-shadow:inset 0 -2px 0 var(--accent)}
.prog{margin:10px 12px 0;height:6px;background:#0a0807;border:1px solid #3d301e}.prog i{display:block;height:100%;width:64%;background:var(--accent)}
.list{margin:10px 12px 0;border:1px solid #3d301e}
.lr{display:grid;grid-template-columns:34px 1fr 110px 110px 90px;align-items:center;gap:8px;height:36px;padding:0 8px;border-bottom:1px solid #2a2219;font-size:13px}
.lr.h{height:26px;color:#9c8f78;font-size:11px;text-transform:uppercase;letter-spacing:.6px}
.lr.sel{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.lr .itm{width:26px;height:26px}
.g{color:#5fd39a;font-weight:600}
.foot{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:12px}
.buy{height:34px;width:260px;display:flex;align-items:center;justify-content:center;gap:8px;background:var(--accent);color:#120e09;font-weight:700;border-radius:4px}'''
rows=[('Runecloth Belt','#1eff00','shirt','#2a7a2a','#0a2a0a',(0,42,10),(1,5,0),'+62s'),
      ('Heavy Leather Ball','#ffffff','star','#7a6a4a','#2a2010',(0,8,0),(0,25,0),'+17s'),
      ('Ironwood Staff','#0070dd','sword','#2a4a9a','#0a1a3a',(2,10,0),(4,80,0),'+2g 70s'),
      ('Pattern: Mooncloth','#1eff00','book','#3a7a3a','#0a2a0a',(1,20,0),(2,5,0),'+85s'),
      ('Silk Cloth x20','#ffffff','layers','#7a7a7a','#2a2a2a',(0,60,0),(1,40,0),'+80s'),
      ('Bloodstone Ring','#0070dd','target','#9a2a3a','#3a0a10',(3,0,0),(5,10,0),'+2g 10s')]
def money(t):
    g,s,c=t; return coins(g if g else None, s if (s or not g) else None)
lr='<div class="lr h"><span></span><span>Item</span><span>Price</span><span>Vendor / value</span><span>Profit</span></div>'
for i,(n,q,ic,c1,c2,pr,vv,pf) in enumerate(rows):
    lr+=f'<div class="lr{" sel" if i==2 else ""}">{itm(ic,c1,c2,26)}<span style="color:{q}">[{n}]</span><span>{money(pr)}</span><span>{money(vv)}</span><span class=g>{pf}</span></div>'
tabs=''.join(f'<div class="tb2{" on" if k=="Disenchant" else ""}">{I(i,"var(--accent)" if k=="Disenchant" else "#9c8f78",14)}{k}</div>' for i,k in (('coin','Vendor'),('sparkle','Disenchant'),('flame','Flips'),('layers','Crafting'),('eye','Watchlist')))
modes=''.join(f'<div class="tb2">{I(i,"var(--accent)",14)}{k}</div>' for i,k in (('scan','Scan'),('layers','Full scan'),('infinity','Continuous')))
vf=(f'<div class="frame vf"><div class=vfh><img src=img/vendorfloor-256.png>VENDORFLOOR<span class=rbtn>{I("list","#9c8f78",13)}</span></div>'
    f'<div class=trow>{tabs}</div><div class=trow>{modes}</div><div class=prog><i></i></div><div class=list>{lr}</div>'
    f'<div class=foot><div class=buy>{I("bag","#120e09",16)}Buy next find</div><span style="color:#9c8f78">Profit today</span>{coins(48,20)}</div></div>')
page('vf_action','vendorfloor','Buy below vendor price',[('coin','Vendor and disenchant finds'),('flame','Market flips far below the usual price'),('bag','One key: check, buy, collect, sell'),('chart','Real profit per day on the website')],{'js':f"const d=document.createElement('div');d.innerHTML={html(vf)};return [d.firstChild];",'css':vf_css},layout='narrow')

# ---------------- TransmogSweep gallery
ts_css=COMMON_CSS+'''.ts{width:640px;padding-bottom:12px}
.gal{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:12px}
.gt{background:#1e1912;border:1px solid #3d301e;border-radius:4px;padding:8px 4px 6px;display:flex;flex-direction:column;align-items:center;gap:6px;font-size:11.5px}
.gt .pv{width:62px;height:78px;border-radius:4px;display:grid;place-items:center}
.gt.sel{border-color:var(--accent);box-shadow:0 0 14px color-mix(in srgb,var(--accent) 30%,transparent)}'''
cols=[('#a335ee','#2a0a4a'),('#0070dd','#0a1a3a'),('#1eff00','#0a2a0a'),('#a335ee','#2a0a4a'),('#0070dd','#0a1a3a'),('#1eff00','#0a2a0a')]
icons=['shirt','sword','shirt','star','sword','shirt','shirt','target','sword','shirt','droplet','shirt']
gal=''.join(f'<div class="gt{" sel" if i==0 else ""}"><div class=pv style="background:radial-gradient(circle at 50% 35%,{cols[i%6][0]}55,{cols[i%6][1]});box-shadow:inset 0 0 0 1px {cols[i%6][0]}88">{I(icons[i],"#fff",30)}</div>{coins(None,[12,48,75,90,1,5,33,60,80,22,14,9][i]) if i%4 else coins(1+i//4,20)}</div>' for i in range(12))
tmodes=''.join(f'<div class="tb2{" on" if k=="Appearances" else ""}">{I(i,"var(--accent)" if k=="Appearances" else "#9c8f78",14)}{k}</div>' for i,k in (('shirt','Appearances'),('book','Recipes'),('sparkle','Collectibles')))
ts=(f'<div class="frame ts"><div class=vfh><img src=img/transmogsweep-256.png>TRANSMOGSWEEP<span class=rbtn>{I("gear","#9c8f78",13)}</span></div>'
    f'<div class=trow>{tmodes}</div><div class=trow><div class=tb2>{I("scan","var(--accent)",14)}Scan</div><div class=tb2>{I("grid","var(--accent)",14)}Gallery</div><div class=tb2>{I("list","#9c8f78",14)}List</div></div>'
    f'<div class=gal>{gal}</div><div class=foot><div class=buy>{I("bag","#120e09",16)}Buy top to bottom</div><span style="color:#9c8f78">142 looks · total</span>{coins(38,15)}</div></div>')
page('ts_action','transmogsweep','Every look you are missing',[('shirt','Uncollected appearances, cheapest first'),('grid','Gallery or list'),('book','Recipes your character has not learned'),('bag','One click per purchase')],{'js':f"const d=document.createElement('div');d.innerHTML={html(ts)};return [d.firstChild];",'css':vf_css+ts_css},layout='narrow')

# ---------------- ProcFlare alert
pf_css=COMMON_CSS+'''.pfst{position:relative;width:640px;height:520px}
.flash{display:none}
.big{position:absolute;left:50%;top:40px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:10px}
.bigi{width:120px;height:120px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 40% 35%,#9ad8ff,#1d5fa8 55%,#071a33);box-shadow:0 0 0 3px #0a0807,0 0 0 5px var(--accent),0 0 60px var(--accent),0 0 120px color-mix(in srgb,var(--accent) 60%,transparent)}
.bigl{font-family:Cinzel;font-size:26px;letter-spacing:2px;text-shadow:0 0 18px var(--accent)}
.secs{font-size:30px;font-weight:700;color:#fff;text-shadow:0 2px 4px #000}
.small{position:absolute;bottom:40px;left:50%;transform:translateX(-50%);display:flex;gap:14px}
.si{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:13px;color:#d9cfbb}
.sic{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;box-shadow:0 0 0 2px #0a0807,0 0 0 3px #5a4729;position:relative}
.sic b{position:absolute;bottom:-4px;right:-6px;background:#0a0807;border:1px solid #3d301e;border-radius:8px;padding:0 5px;font-size:12px}'''
smalls=''.join(f'<div class=si><div class=sic style="background:radial-gradient(circle at 40% 35%,{a},{b})">{I(ic,"#fff",22)}<b>{t}</b></div>{n}</div>' for ic,a,b,t,n in (('sword','#f0c96e','#6a4a10','12','Crusader'),('flame','#ff8a3d','#5a1a0a','8','Enrage'),('star','#c9a8ff','#3a1a6a','15','Trinket'),('pulse','#7fd38a','#0a3a1a','5','Flurry')))
pf=f'<div class=pfst><div class=flash></div><div class=big><div class=bigi>{I("sparkle","#fff",54)}</div><div class=bigl>CLEARCASTING</div><div class=secs>12</div></div><div class=small>{smalls}</div></div>'
page('pf_action','procflare','Never miss a proc',[('sparkle','Big alert, sound and screen flash'),('sound','Melee and caster sound packs'),('sword','Weapon, trinket and talent procs'),('pulse','Works in combat')],{'js':f"const d=document.createElement('div');d.innerHTML={html(pf)};return [d.firstChild];",'css':pf_css+'.scene{box-shadow:inset 0 0 180px 50px rgba(79,178,255,.32)}'},layout='narrow')

# ---------------- SwingCast bars
sc_css=COMMON_CSS+'''.scst{width:560px;display:flex;flex-direction:column;gap:14px;transform:scale(1.2)}
.cb{height:42px;position:relative;background:#0a0807;border:1px solid #3d301e;box-shadow:0 10px 30px #0008;display:flex;align-items:center}
.cb .fill{position:absolute;left:0;top:0;bottom:0;width:68%;background:linear-gradient(180deg,#ffb04d,#ff8c1a 60%,#c96a0e)}
.cb .lat{position:absolute;right:0;top:0;bottom:0;width:9%;background:#c0392b99}
.cb .t{position:relative;z-index:1;flex:1;padding:0 12px;font-weight:600;color:#120e09}
.cb .r{position:relative;z-index:1;padding:0 12px;font-weight:700;color:#f2ead8;text-shadow:0 1px 2px #000}
.cbi{width:42px;height:42px;flex:none;display:grid;place-items:center;background:radial-gradient(circle at 40% 35%,#ffb04d,#6a2a0a);border-right:1px solid #3d301e;position:relative;z-index:1}
.sw2{height:22px;position:relative;background:#0a0807;border:1px solid #3d301e;font-size:13px;display:flex;align-items:center}
.sw2 .fill{position:absolute;left:0;top:0;bottom:0;background:#c9ccd3}
.sw2 span{position:relative;z-index:1;padding:0 8px;font-weight:600;color:#120e09}
.sw2 .r{margin-left:auto;color:#f2ead8;text-shadow:0 1px 2px #000}
.lab{font-size:12px;color:#9c8f78;letter-spacing:.5px;margin-top:6px}'''
sc=(f'<div class=scst><div class=lab>CAST BAR</div><div class=cb><div class=cbi>{I("flame","#fff",18)}</div><div style="position:relative;flex:1;height:100%;display:flex;align-items:center"><div class=fill></div><div class=lat></div><span class=t>Fireball</span><span class=r>1.1 s</span></div></div>'
    f'<div class=lab>SWING STRIP · MAUL QUEUED</div><div class=sw2><div class=fill style="width:55%;background:linear-gradient(90deg,#ff8c1a,#ffb04d)"></div><span>Main hand</span><span class=r>1.3 s</span></div>'
    f'<div class=sw2><div class=fill style="width:30%"></div><span>Off hand</span><span class=r>2.0 s</span></div></div>')
page('sc_action','swingcast','Cast bar plus swing timer',[('chart','Spell icon, cast time, latency zone'),('sword','Swing strip for main and off hand'),('flame','Tinted while Maul or Heroic Strike is queued'),('sliders','Height, font and every colour')],{'js':f"const d=document.createElement('div');d.innerHTML={html(sc)};return [d.firstChild];",'css':sc_css},layout='narrow')

# ---------------- SpikeSpotter ranking
ss_css=COMMON_CSS+'''.ssw{width:560px;padding-bottom:12px}
.kp{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px}
.k{background:#1e1912;border:1px solid #3d301e;border-radius:4px;text-align:center;padding:8px}.k b{display:block;font-size:20px}.k span{font-size:11px;color:#9c8f78}
.rk{display:grid;grid-template-columns:150px 1fr 70px 60px;gap:10px;align-items:center;margin:0 12px;height:30px;font-size:13px;border-bottom:1px solid #2a2219}
.rk.h{color:#9c8f78;font-size:11px;text-transform:uppercase;height:24px}
.rk .bar{height:8px;background:#0a0807;border:1px solid #3d301e}.rk .bar i{display:block;height:100%;background:var(--accent)}'''
rk='<div class="rk h"><span>Addon</span><span></span><span>Total</span><span>Worst</span></div>'+''.join(f'<div class=rk><span>{n}</span><div class=bar><i style="width:{w}%"></i></div><span>{t}</span><span>{m}</span></div>' for n,w,t,m in (('FishingHelper',100,'1.42 s','61 ms'),('LootTracker',64,'0.91 s','38 ms'),('QuestGuide',41,'0.58 s','22 ms'),('BagSort',22,'0.31 s','17 ms'),('ChatPlus',9,'0.12 s','11 ms')))
ssw=(f'<div class="win ssw"><div class=vfh><img src=img/spikespotter-256.png>SPIKESPOTTER<span class=rbtn>{I("close","#9c8f78",12)}</span></div>'
     f'<div class=kp><div class=k><b>37</b><span>spikes</span></div><div class=k><b>6</b><span>by the game</span></div><div class=k><b>40 ms</b><span>threshold</span></div></div>{rk}'
     f'<div class=foot><div class=btn style="position:static">{I("reset","var(--accent)",14)}Reset</div><div class=btn style="position:static">{I("copy","var(--accent)",14)}Copy report</div></div></div>')
page('ss_action','spikespotter','Find the addon behind the stutter',[('pulse','Catches short FPS drops'),('chart','Ranks the addons that used those frames'),('target','Game or addon: tells them apart'),('copy','Copy the report for a bug report')],{'js':f"const d=document.createElement('div');d.innerHTML={html(ssw)};return [d.firstChild];",'css':vf_css+ss_css},layout='narrow')

# ---------------- ProfCD window
pc_css=COMMON_CSS+'''.pcw{width:600px;padding-bottom:12px}
.pr{display:grid;grid-template-columns:34px 1fr 140px 120px;gap:10px;align-items:center;margin:0 12px;height:38px;border-bottom:1px solid #2a2219;font-size:13px}
.pr.h{color:#9c8f78;font-size:11px;text-transform:uppercase;height:24px;margin-top:10px}
.ch{margin:12px 12px 0;color:var(--accent);font-family:Cinzel;font-size:14px;letter-spacing:1px}
.rdy{color:#5fd39a;font-weight:600}.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}'''
def prow(ic,c1,c2,n,cd,mats,mc):
    return f'<div class=pr>{itm(ic,c1,c2,28)}<span>{n}</span><span>{cd}</span><span><i class=dot style="background:{mc}"></i>{mats}</span></div>'
pc=(f'<div class="win pcw"><div class=vfh><img src=img/profcd-256.png>PROFCD<span class=rbtn>{I("close","#9c8f78",12)}</span></div>'
    '<div class="pr h"><span></span><span>Cooldown</span><span>Ready in</span><span>Mats</span></div>'
    '<div class=ch>Ben · Alchemy</div>'+prow('droplet','#c94a2a','#4a1a0a','Transmute: Arcanite','<span class=rdy>Ready</span>','in bags','#5fd39a')
    +prow('coin','#e8c35a','#5a4010','Transmute: Gold','42 min','in bank','#e8c35a')+prow('star','#c9ccd3','#4a4a50','Transmute: Truesilver','<span class=rdy>Ready</span>','missing 2','#e0705c')
    +'<div class=ch>Twink · Tailoring</div>'+prow('shirt','#9ad8ff','#1d5fa8','Mooncloth','2 d 4 h','in bags','#5fd39a')+prow('layers','#c9a8ff','#3a1a6a','Salt Shaker','<span class=rdy>Ready</span>','in bags','#5fd39a')+'</div>')
page('pc_action','profcd','Profession cooldowns at a glance',[('clock','Every cooldown of every character'),('bag','Mats in bags, in bank or missing'),('book','Recipes read from the game'),('users','A second account can be linked')],{'js':f"const d=document.createElement('div');d.innerHTML={html(pc)};return [d.firstChild];",'css':vf_css+pc_css},layout='narrow')

# ---------------- StatTrim: stats panel in edit mode
st_css=COMMON_CSS+'''.stp{width:330px;padding:10px 0 12px;transform:scale(1.25)}
.cat{display:flex;align-items:center;gap:8px;margin:8px 10px 2px;padding:6px 8px;background:#1e1912;border:1px solid #3d301e;border-radius:4px;font-family:Cinzel;font-size:13px;letter-spacing:1px}
.srow{display:flex;align-items:center;gap:8px;margin:0 10px;padding:4px 8px;font-size:13px;border-bottom:1px solid #2a2219}
.srow .v{margin-left:auto;font-weight:600}
.srow.off{opacity:.4}
.cb2{width:14px;height:14px;border:1px solid #5a4729;background:#0a0807;display:grid;place-items:center}
.cb2.on{background:var(--accent);border-color:var(--accent)}
.arr{display:flex;gap:2px;color:#9c8f78;font-size:11px}
.gearb{position:absolute;top:-14px;right:10px}'''
def srow(n,v,on=True):
    return f'<div class="srow{"" if on else " off"}"><span class="cb2{" on" if on else ""}">{I("star","#120e09",9) if on else ""}</span><span>{n}</span><span class=v>{v}</span><span class=arr>{I("chevron_down","#9c8f78",10)}</span></div>'
stp=(f'<div class="frame stp" style="position:relative"><span class="rbtn gearb" style="border-color:var(--accent)">{I("gear","var(--accent)",13)}</span>'
     f'<div class=cat><span class="cb2 on"></span>Attributes</div>'+srow('Strength','182')+srow('Agility','64')+srow('Stamina','201')+srow('Intellect','31',False)+srow('Spirit','45',False)
     +f'<div class=cat><span class="cb2 on"></span>Melee</div>'+srow('Attack Power','612')+srow('Crit Chance','7.40%')+srow('Hit Chance','5.00%')
     +f'<div class=cat><span class="cb2"></span>Defense</div>'+srow('Armor','3124')+srow('Dodge','6.12%')+'</div>')
page('st_action','stattrim','A tidy character window',[('list','Hide stats or whole categories'),('layers','Merge categories into one list'),('move','Reorder with arrows'),('gear','Edit right in the character window')],{'js':f"const d=document.createElement('div');d.innerHTML={html(stp)};return [d.firstChild];",'css':st_css},layout='narrow')
