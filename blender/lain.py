import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *
K=float(sys.argv[1]);SP=int(sys.argv[2]);SD=sys.argv[3];ONLY=sys.argv[4].split(',') if len(sys.argv)>4 else None
os.makedirs(R+'/work/'+SD,exist_ok=True);LL.rotation_euler=RR.rotation_euler=(0,0,0);C.data.dof.use_dof=False
T1=mat('tumblr').node_tree.nodes['Principled BSDF'];T1.inputs['Emission Strength'].default_value=10
def go(n,w,h):
    p=f'{R}/work/{SD}/{n}.png'
    if os.path.exists(p) or (ONLY and n not in ONLY): return
    engine(int(w*K),int(h*K),SP);sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.adaptive_threshold=.04;sc.cycles.use_light_tree=False;sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('S',n,flush=True)
# gerbang geser
gp=E('gerbang',(3.42,-6.72,0),0,None);k=M('biru');W=4.5
for z in(.12,.5,1.62): rod((0,0,z),(W,0,z),.022,k,gp)
for x in(0,W/2,W): rod((x,0,.1),(x,0,1.64),.024,k,gp)
for i in range(int(W/.115)): rod((.115*(i+.5),0,.12),(.115*(i+.5),0,1.62),.009,k,gp,8)
box((0,-.012,.12),(W,.012,.5),k,gp,0)
for x in(.4,W-.4): cyl((x,0,.05),.05,.04,M('besi'),gp,'y')
box((3.4,-6.76,.018),(12.6,-6.68,.028),M('besi'),None,0)
al=box((7.93,-7.19,1.12),(8.07,-7.165,1.34),M('hitam'),None,.008);led=mat('ledkartu','#3ddc84',.4,emit=1);lb=led.node_tree.nodes['Principled BSDF'];cyl((8.0,-7.195,1.28),.012,.01,led,None,'y');box((7.965,-7.193,1.16),(8.035,-7.189,1.22),M('plastik'),None,.003)
lp=[]
for x in(3.2,8.0): # lampu tiang gerbang
    m=mat('ltiang'+str(x),'#ffe3b8',.3,emit=.01);cyl((x,-6.95,1.74),.07,.04,M('besih'));cyl((x,-6.95,1.83),.055,.15,m,None,bev=.01);cyl((x,-6.95,1.915),.075,.03,M('besih'));q=point('ltg'+str(x),(x,-7.12,1.86),0,(1,.78,.5),.05);lp.append((q.data,m.node_tree.nodes['Principled BSDF']))
def tl(v):
    for l,b in lp: l.energy=40*v;b.inputs['Emission Strength'].default_value=7*v
def gerbang(n,buka,malam,on,ev,pagi=False):
    gp.location.x=3.42+(4.75 if buka else 0);light(malam,on);tl(on('kx'));C.data.lens=31;look(C,(5.0,-15.6,1.8),(5.9,-4,1.45));sc.view_settings.exposure=ev;c='#3ddc84' if buka else '#ff4a2e';lb.inputs['Emission Color'].default_value=hexc(c);lb.inputs['Emission Strength'].default_value=6
    if pagi: SKY['qwantani_dusk_2_puresky'].default_value=.7;SKY['kloofendal_48d_partly_cloudy_puresky'].default_value=.45;SKY['qwantani_night_puresky'].default_value=0;TN.inputs[1].default_value=(1,1,1.05);sun.energy=2.2;sun.color=(1,.7,.45);SUN.rotation_euler=(math.radians(74),0,math.radians(48))
    go(n,1600,1040)
RUMAH=lambda k:1 if k[0]=='k' or k in('jalan','plang','202','203','301','101','sign','dapur') else 0
TIDUR=lambda k:1 if k[0]=='k' or k in('jalan','plang','301','301g') else 0
gerbang('g-senja',True,.42,RUMAH,.35);gerbang('g-malam',True,.95,RUMAH,.9);gerbang('g-tutup',False,1,TIDUR,1.0);gerbang('g-pagi',True,.3,lambda k:0,.35,True)
# gedung sore untuk mode diam & foto pembuka
setup(30);C.data.dof.use_dof=False;tl(0);gp.location.x=300;go('gedung',1920,1080)
# Oyen dari dekat di halaman
light(.22,lambda k:0);C.data.lens=85;look(C,(7.75,-7.95,.40),(6.66,-6.2,.25));C.data.dof.use_dof=True;C.data.dof.aperture_fstop=1.8;C.data.dof.focus_distance=2.0;sc.view_settings.exposure=.35;go('oyen',900,1125)
# Oyen potongan tembus pandang
if not ONLY or 'oyen-potong' in ONLY:
    C.data.dof.use_dof=False;sc.render.film_transparent=True
    for o in sc.objects:
        if o.type in('MESH','FONT','LIGHT'): o.hide_render=True
    c=cat((60,0,0),-.35,None,1.0,True)
    for o in c.children: o.hide_render=False
    for p,e in(((61,-1.4,1.3),60),((58.9,-1.3,.7),30),((60.3,1.4,1.2),26)): point('px',p,e,(1,.95,.88),.35)
    BG.inputs[1].default_value=.25;light(0,lambda k:0);sun.energy=0;SUN.hide_render=True;sc.view_settings.exposure=1.0;C.data.lens=165;look(C,(60,-1.6,.31),(60.012,0,.140));sc.render.image_settings.color_mode='RGBA'
    engine(int(700*K),int(840*K),SP);sc.render.image_settings.color_mode='RGBA';sc.cycles.use_light_tree=False;sc.render.filepath=f'{R}/work/{SD}/oyen-potong.png';bpy.ops.render.render(write_still=True);print('S oyen-potong')
