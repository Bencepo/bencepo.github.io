import re,json,sys
repos={'vendorfloor':['Settings.lua'],'procflare':['ProcFlare.lua','Rebuff.lua'],'swingcast':['SwingCast.lua'],'stattrim':['StatTrim.lua'],'spikespotter':['SpikeSpotter.lua'],'profcd':['ProfCD.lua'],'trinketdock':['TrinketDock.lua'],'transmogsweep':['TransmogSweep.lua'],'bonanza':['Bonanza.lua']}
out={}
for r,fs in repos.items():
    s=''.join(open(f'/home/claude/{r}/{f}').read() for f in fs)
    secs=[]
    for m in re.finditer(r':Section\(\s*"([^"]*)"\s*,\s*(?:L\[)?"([^"]*)"\]?\s*,\s*([^,]+?)\s*,\s*(?:"([^"]*)")?',s):
        secs.append({'key':m.group(1),'title':m.group(2),'h':m.group(3),'icon':m.group(4),'pos':m.start()})
    for i,sc in enumerate(secs):
        end=secs[i+1]['pos'] if i+1<len(secs) else sc['pos']+6000
        body=s[sc['pos']:end]
        ctl=[]
        for m in re.finditer(r':(Check|Slider|Dropdown|Button|Text)\(\s*([^,()]*?),\s*([^,()]*?),\s*(?:L\[)?"((?:[^"\\]|\\.)*)"',body):
            ctl.append((m.group(1),m.group(2).strip(),m.group(3).strip(),m.group(4)))
        for m in re.finditer(r':Button\(\s*(?:L\[)?"((?:[^"\\]|\\.)*)"\]?\s*,\s*(\d+)',body):
            ctl.append(('Btn','','',m.group(1)))
        sc['ctl']=ctl; del sc['pos']
    tiles=re.findall(r'\{\s*"(\w+)"\s*,\s*(?:L\[)?"([^"]+)"\]?\s*,\s*function',s)
    w=re.search(r'width\s*=\s*(\d+)\s*,\s*height',s)
    out[r]={'secs':secs,'tiles':tiles[:6],'width':int(w.group(1)) if w else 400}
json.dump(out,open('/tmp/ui.json','w'),indent=1)
for r,v in out.items():
    print('==',r,v['width'],'tiles',v['tiles'])
    for sc in v['secs']: print('  ',sc['title'],sc['icon'],len(sc['ctl']), [c[3][:22] for c in sc['ctl']][:8])
