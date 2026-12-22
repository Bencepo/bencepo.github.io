import json,subprocess,sys,os
UI=json.load(open('/tmp/ui.json'))
ACC={'bonanza':'#7fbf3f','vendorfloor':'#e0b45a','procflare':'#4fb2ff','swingcast':'#ff8c1a','stattrim':'#1ec93c','transmogsweep':'#a335ee','trinketdock':'#4fc2f7','spikespotter':'#e5392d','profcd':'#1ec83c'}
LOGO={'bonanza':'leveltrail'}
NAME={'bonanza':'Bonanza','vendorfloor':'VendorFloor','procflare':'ProcFlare','swingcast':'SwingCast','stattrim':'StatTrim','transmogsweep':'TransmogSweep','trinketdock':'TrinketDock','spikespotter':'SpikeSpotter','profcd':'ProfCD'}
def sections(key, opens, vals=None, hs=None):
    vals=vals or {}; hs=hs or {}
    out=[]
    for s in UI[key]['secs']:
        o=s['title'] in opens
        ctl=[]
        if o:
            for c in s['ctl']:
                t,col,y,lb=c
                if t=='Btn': continue
                try: y=int(y)
                except: y=-8
                v=vals.get(lb)
                if v is None: v=next((vv for kk,vv in vals.items() if kk and not kk.startswith('__') and lb.startswith(kk)),None)
                if v=='__skip': continue
                ctl.append([t,col if col in('L','R') else (int(col) if col.lstrip('-').isdigit() else 16),y,lb,v])
            ctl+= [x for x in vals.get('__extra_'+s['title'],[])]
        out.append({'title':s['title'],'icon':s['icon'],'open':o,'ctl':ctl,'h':hs.get(s['title'],int(s['h']) if s['h'].strip().isdigit() else 60)})
    return out
def menu(key, opens, vals=None, hs=None, tiles=None, info=None, width=None):
    return {'accent':ACC[key],'name':NAME[key],'ver':'v2.0','logo':LOGO.get(key,key),'width':width or min(UI[key]['width'],440),
            'tiles':tiles if tiles is not None else UI[key]['tiles'],'info':info,'sections':sections(key,opens,vals,hs)}
def page(name, key, title, points, parts_js, layout=""):
    cfg={'accent':ACC[key],'name':NAME[key],'logo':LOGO.get(key,key),'title':title,'points':points,'layout':layout}
    html=f'''<!doctype html><html><head><meta charset=utf-8><link rel=stylesheet href=kit.css><style>{parts_js.get("css","")}</style></head><body>
<script src=kit.js></script><script>
const cfg={json.dumps(cfg)};
cfg.parts=(function(){{ {parts_js["js"]} }})();
scene(cfg);
</script></body></html>'''
    open(f'{name}.html','w').write(html)
    return name
