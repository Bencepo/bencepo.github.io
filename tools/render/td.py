from gen import *
m=menu('trinketdock',['Buttons','Button look'],vals={
 'The style Blizzard (game look) keeps the game\'s buttons. Pick another style under Appearance.':'__skip','Scale':[0.42,'1.25',140],'Shape':['Rounded',150],'Spacing':[0.25,'4 px',110],'Frame line':True,'Hover colour':True,
 '__extra_Button look':[['Swatch',140,-58,'','#3d301e'],['Swatch',140,-82,'','#4fc2f7']]},
 hs={'Buttons':100,'Button look':150},info=None)
m['sections']=[s for s in m['sections'] if not (s['title']=='Button look')] [:2]+[s for s in m['sections'] if s['title']=='Button look']+[s for s in m['sections'] if s['title'] not in('Buttons','Flyout','Button look')]
page('td_menu','trinketdock','Settings that apply live',[('target','Square, rounded or round buttons'),('droplet','Frame, background and every colour'),('layers','Spacing, padding, opacity, scale'),('key','Key bindings for both trinkets')],
 {'js':f'return [windowFrame({json.dumps(m)})];'})
