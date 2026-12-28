import sys;sys.path.insert(0,'/kerja/kos/work')
from film import *
W,Hh,S=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);only=sys.argv[4].split(',') if len(sys.argv)>4 else None
setup(239);engine(W,Hh,S);sc.cycles.diffuse_bounces=4;sc.cycles.max_bounces=7;sc.cycles.adaptive_threshold=.02;sc.view_settings.view_transform='Raw';sc.view_settings.look='None';sc.view_settings.exposure=0
sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
desc=lambda o:[o]+[y for c in o.children for y in desc(c)]
keep=set(desc(HERO))|set(desc(KOTA))
for o in sc.objects:
    if o.type in('MESH','FONT','LIGHT') and o not in keep: o.hide_render=True
r=HERO
def ghost(a,b,m):
    o=box(a,b,m,r,0);o.visible_camera=False;return o
ghost((0,-.12,0),(3.1,-.02,2.67),wl(WALL['b']));ghost((-.1,-.1,-.2),(3.2,3.6,-.01),st);ghost((-.12,-.1,0),(.05,3.5,2.67),st);ghost((3.05,-.1,0),(3.22,3.5,2.67),st);ghost((-.1,-.1,2.68),(3.2,3.6,2.8),st)
for o in keep:
    if o.type=='MESH' and any(k in o.name for k in('hours','minutes')): o.hide_render=True
# strip led di tepi plafon
led=mat('led','#ffffff',.5,emit=.0);LB=led.node_tree.nodes['Principled BSDF']
for a,b in(((.075,.1,2.60),(.09,3.36,2.615)),((.075,3.345,2.60),(3.02,3.36,2.615)),((3.01,.1,2.60),(3.025,3.36,2.615))): box(a,b,led,r,0)
DL=point('dl',(1.52+.16,3.08-.0,.747+.315),0,(1,.78,.5),.025,r)
for o in sc.objects:
    if o.type=='LIGHT' and o not in(DL,): o.data.energy=0
BLB=MATS['bohlam'].node_tree.nodes['Principled BSDF'];TB=MATS['tumblr'].node_tree.nodes['Principled BSDF'];LY=MATS['layar'].node_tree.nodes['Principled BSDF']
CE=LAMPS['202'];CYC.hide_render=True;SUN.hide_render=False
def off():
    for w in KW: w.inputs['Emission Strength'].default_value=0
    BG.inputs[0].default_value=(1,1,1,1);BG.inputs[1].default_value=0;sun.energy=0;CE[0].energy=0;CE[1].inputs['Emission Strength'].default_value=0;DL.data.energy=0;BLB.inputs['Emission Strength'].default_value=0;TB.inputs['Emission Strength'].default_value=0;LY.inputs['Emission Strength'].default_value=0;LB.inputs['Emission Strength'].default_value=0;wd.cycles_visibility.diffuse=wd.cycles_visibility.glossy=True
def sky(): BG.inputs[1].default_value=3
def aim(d): sun.energy=9;sun.color=(1,1,1);sun.angle=.012;SUN.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def pagi(): aim((-.55,-1,-.62))
def sore(): aim((.42,-1,-.36))
def ceil(): CE[0].energy=70;CE[1].inputs['Emission Strength'].default_value=9
def meja(): DL.data.energy=16;BLB.inputs['Emission Strength'].default_value=30
def tumblr(): TB.inputs['Emission Color'].default_value=hexc('#ffcf87');TB.inputs['Emission Strength'].default_value=40
def strip(): LB.inputs['Emission Strength'].default_value=22
def laptop_(): LY.inputs['Emission Strength'].default_value=3
def kota_():
    for w in KW: w.inputs['Emission Strength'].default_value=2.4
def mask():
    BG.inputs[1].default_value=1;wd.cycles_visibility.diffuse=wd.cycles_visibility.glossy=False
    for o in KOTA.children: o.hide_render=True
os.makedirs(R+'/work/lab',exist_ok=True)
P=dict(sky=sky,pagi=pagi,sore=sore,ceil=ceil,meja=meja,tumblr=tumblr,strip=strip,laptop=laptop_,kota=kota_,mask=mask)
for k,fn in P.items():
    if only and k not in only: continue
    off();kota(True);fn();sc.render.filepath=f'{R}/work/lab/{k}.exr';bpy.ops.render.render(write_still=True);print('L',k,flush=True)
bpy.context.view_layer.update()
def pj(p): q=wcv(sc,C,r.matrix_world@Vector(p));return [round(q.x,4),round(1-q.y,4)]
json.dump(dict(ceil=pj((1.55,1.6,2.27)),meja=pj((1.68,3.0,1.1)),laptop=pj((1.95,3.05,.88)),strip=pj((.08,3.1,2.6)),tumblr=pj((.75,3.33,2.36)),kota=pj((1.65,3.4,1.55)),jam=pj((2.68,3.31,1.94)),jamr=pj((2.84,3.31,1.94)),uku=pj((2.72,.95,.75)),kucing=pj((1.86,1.12,.2))),open(R+'/work/lab/titik.json','w'))
