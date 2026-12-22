from gen import *
def M(key,opens,vals,hs,width=None,extra=None):
    m=menu(key,opens,vals,hs,width=width)
    if extra:
        for s in m['sections']:
            if s['title'] in extra: s['ctl']=extra[s['title']]; s['open']=True
    return m
def P(name,key,title,points,m):
    page(name,key,title,points,{'js':f'return [windowFrame({json.dumps(m)})];'})
P('vf_menu','vendorfloor','Your rules for every find',[('coin','Minimum profit per item, per cent or bag slot'),('clock','Spending and price limits'),('flame','Market flips with your own window'),('palette','Logo, Slate or Graphite style')],
  M('vendorfloor',['Profit','Limits'],{'Minimum profit per unit (silver)':[0.3,'20 s',190],'Minimum profit in percent':[0.2,'25 %',190],'Minimum profit per bag slot':[0.1,'off',190],'Minimum net profit (silver)':[0.15,'10 s',190],
   'Spending limit per session':[0.4,'50 g',190],'Keep bag slots free':[0.2,'4',190],'Max price per purchase':[0.5,'10 g',190],'Units per purchase (stackable goods)':[0.3,'20',190]},{},width=520))
P('pf_menu','procflare','Sounds and alerts your way',[('sound','12 own sounds in two packs'),('bell','Flash, other procs, target procs'),('chart','Proc counter per fight'),('refresh','Rebuff icon out of combat')],
  M('procflare',['Alerts','Sound'],{'Longest proc':[0.4,'30 s',150],'Size':[0.5,'100 %',150],'Sound pack':['Melee',170],'Clearcasting sound':['War horn',170],'Sound channel':['Sound effects',170],'Proc sound':['Axe clash',170],'Volume':[0.75,'75 %',150]},{'Alerts':150,'Sound':150},width=520))
P('sc_menu','swingcast','Every part of the bar',[('chart','Icon, cast time, latency zone'),('sword','Swing strip with seconds'),('sliders','Height, font and size'),('droplet','Every colour')],
  M('swingcast',['Cast bar','Swing strip'],{},{'Cast bar':70,'Swing strip':70},width=500,extra={
   'Cast bar':[['Check','L',-8,'Spell icon',True],['Check','L',-32,'Remaining cast time',True],['Check','R',-8,'Latency zone',True],['Check','R',-32,'Icon inside the bar',True]],
   'Swing strip':[['Check','L',-8,'Show swing strip',True],['Check','L',-32,'Seconds on the strip',True],['Check','R',-8,'Off-hand strip',True],['Check','R',-32,'Hide built-in bars',True]]}))
P('ss_menu','spikespotter','On only while you test',[('pulse','Watch for spikes'),('bell','Chat message per spike'),('sliders','Spike threshold 20 to 150 ms'),('stop','Off: costs nothing')],
  M('spikespotter',['Monitoring'],{'Spike threshold':[0.15,'40 ms',200]},{},width=520))
P('pc_menu','profcd','Simple on purpose',[('gear','Minimap button or macro'),('users','Other characters and a linked account'),('bell','Chat notice when ready'),('palette','Logo, Slate or Graphite style')],
  M('profcd',['Options','Second account'],{'':'__skip'},{},width=580,extra={'Second account':[['Btn','L',-8,'Link other account','link'],['Text',300,-12,'Linked: none',160]]}))
P('ts_menu','transmogsweep','Only what you want to see',[('shirt','Unique looks or every source'),('target','Usable by your class and level'),('gavel','Vendor price column, max cost'),('book','Recipes learnable now')],
  M('transmogsweep',['List','Auction house'],{'Max cost after vendoring':['Cost up to',150]},{},width=470))
P('bz_menu','bonanza','Your bar, your parts',[('layers','Bar or list, captions on or off'),('list','Every part can be switched off or moved'),('map','Spots and Loot in their own windows'),('palette','Opacity, background and colours')],
  M('bonanza',['Bonanza bar','Farming'],{'Lock position':False,'Hide in combat':False,'Layout':['Bar',170],'Text alignment':['Left',170],'Size':[0.5,'100 %',150],'Background':[0.6,'60 %',150],'Window opacity':[1,'100 %',150],'Hyperspawn up to':[0.25,'45 s',170],'Value items at':['Auction, else vendor',190],'Text in Spots':[0.3,'13',170]},{'Bonanza bar':204,'Farming':140},width=560))
