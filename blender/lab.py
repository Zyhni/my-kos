import sys;sys.path.insert(0,'/kerja/kos/work')
from film import *
OUT=sys.argv[5] if len(sys.argv)>5 else 'lab'
W,Hh,S=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);only=sys.argv[4].split(',') if len(sys.argv)>4 and sys.argv[4]!='-' else None
setup(239);engine(W,Hh,S);sc.cycles.diffuse_bounces=4;sc.cycles.max_bounces=7;sc.cycles.adaptive_threshold=.02;sc.cycles.use_light_tree=False;sc.view_settings.view_transform='Raw';sc.view_settings.look='None';sc.view_settings.exposure=0
sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
desc=lambda o:[o]+[y for c in o.children for y in desc(c)]
keep=set(desc(HERO))|set(desc(KOTA))
for o in sc.objects:
    if o.type in('MESH','FONT','LIGHT') and o not in keep: o.hide_render=True
r=HERO
def ghost(a,b,m):
    o=box(a,b,m,r,0);o.visible_camera=False;return o
con=MATS['beton'];st=MATS['luar'];wl=lambda c:MATS['dd'+c];WALL=dict(b='#dcd6c8')
for o in KOTA.children_recursive: o.visible_shadow=False
ghost((0,-.12,0),(3.1,-.02,2.67),wl(WALL['b']));ghost((-.1,-.1,-.2),(3.2,3.6,-.01),st);box((-.7,-.0,-.4),(.055,3.5,2.9),con,r,0);box((3.045,-.0,-.4),(3.8,3.5,2.9),con,r,0);ghost((-.1,-.1,2.68),(3.2,3.6,2.8),st)
for o in keep:
    if o.type=='MESH' and any(k in o.name for k in('hours','minutes')): o.hide_render=True
# strip led di tepi plafon
led=mat('led','#ffffff',.5,emit=.0);LB=led.node_tree.nodes['Principled BSDF']
for a,b in(((.075,.1,2.60),(.09,3.36,2.615)),((.075,3.345,2.60),(3.02,3.36,2.615)),((3.01,.1,2.60),(3.025,3.36,2.615))): box(a,b,led,r,0)
bpy.context.view_layer.update();HI=r.matrix_world.inverted();V=[]
for o in keep:
    if o.type=='MESH':
        q=[HI@(o.matrix_world@v.co) for v in o.data.vertices[:40]]
        if o.parent and (o.parent.location-Vector((1.52,3.06,.747))).length<.01: V+=[HI@(o.matrix_world@v.co) for v in o.data.vertices]
V=np.array([v[:] for v in V]);print('LAMPU MEJA',V.min(0),V.max(0));dd=np.hypot(V[:,0]-1.52,V[:,1]-3.06);h=V[(dd>dd.max()-.07)&(V[:,2]>.747+.12)];HD=h.mean(0);HZ=h[:,2].min();print('KEPALA',HD,HZ)
bl=mat('bohlam','#fff2d8',.4,emit=.01);BLB=bl.node_tree.nodes['Principled BSDF'];cyl((HD[0],HD[1],HZ+.018),.024,.02,bl,r)
DL=point('dl',(HD[0],HD[1],HZ-.012),0,(1,.78,.5),.022,r)
for o in sc.objects:
    if o.type=='LIGHT' and o not in(DL,): o.data.energy=0
TB=MATS['tumblr'].node_tree.nodes['Principled BSDF'];LY=MATS['layar'].node_tree.nodes['Principled BSDF']
CE=LAMPS['202'];SUN.hide_render=False
wn=sc.world.node_tree
for l in list(BG.inputs[0].links): wn.links.remove(l)
BG.inputs[0].default_value=(1,1,1,1)
def off():
    for w in KW: w.inputs['Emission Strength'].default_value=0
    BG.inputs[1].default_value=0;sun.energy=0;CE[0].energy=0;CE[1].inputs['Emission Strength'].default_value=0;DL.data.energy=0;BLB.inputs['Emission Strength'].default_value=0;TB.inputs['Emission Strength'].default_value=0;LY.inputs['Emission Strength'].default_value=0;LB.inputs['Emission Strength'].default_value=0;sc.world.cycles_visibility.diffuse=sc.world.cycles_visibility.glossy=True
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
    BG.inputs[1].default_value=1;sc.world.cycles_visibility.diffuse=sc.world.cycles_visibility.glossy=False
    for o in KOTA.children_recursive: o.hide_render=True
os.makedirs(R+'/work/'+OUT,exist_ok=True)
P=dict(sky=sky,pagi=pagi,sore=sore,ceil=ceil,meja=meja,tumblr=tumblr,strip=strip,laptop=laptop_,kota=kota_,mask=mask)
for k,fn in P.items():
    if only and k not in only: continue
    off();kota(True);fn();sc.render.filepath=f'{R}/work/{OUT}/{k}.exr';bpy.ops.render.render(write_still=True);print('L',k,flush=True)
bpy.context.view_layer.update()
def pj(p): q=wcv(sc,C,r.matrix_world@Vector(p));return [round(q.x,4),round(1-q.y,4)]
json.dump(dict(ceil=pj((1.55,1.6,2.27)),meja=pj((float(HD[0]),float(HD[1]),float(HD[2]))),laptop=pj((2.02,3.05,.88)),strip=pj((.08,3.1,2.6)),tumblr=pj((.75,3.33,2.36)),kota=pj((1.65,3.4,1.55)),jam=pj((2.68,3.31,1.94)),jamr=pj((2.84,3.31,1.94)),uku=pj((2.72,.95,.75)),kucing=pj((1.86,1.12,.2))),open(R+'/work/'+OUT+'/titik.json','w'))
