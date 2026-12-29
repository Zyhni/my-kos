import sys;sys.path.insert(0,'/kerja/kos/work')
from film import *
SD=sys.argv[4] if len(sys.argv)>4 else 'still';ONLY=sys.argv[5].split(',') if len(sys.argv)>5 else None;os.makedirs(R+'/work/'+SD,exist_ok=True)
def go(n,pos,tgt,lens,night,on,op,w,h,s,ev=0,fst=None,foc=None,city=False,x=None):
    p=f'{R}/work/{SD}/{n}.png'
    if os.path.exists(p) or (ONLY and n not in ONLY): return
    sc.view_settings.exposure=ev;light(night,on);LL.rotation_euler=(0,0,-op);RR.rotation_euler=(0,0,op);kota(city);C.data.lens=lens;look(C,pos,tgt);C.data.dof.use_dof=bool(fst)
    if fst: C.data.dof.aperture_fstop=fst;C.data.dof.focus_distance=foc
    engine(w,h,int(sys.argv[3]) if len(sys.argv)>3 else s);sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.adaptive_threshold=.05;sc.cycles.use_light_tree=False
    if x: x()
    sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('S',n,flush=True)
ALL=lambda k:1
T1=mat('tumblr').node_tree.nodes['Principled BSDF']
def tb(v): T1.inputs['Emission Strength'].default_value=v
KOSONG=('201','302','303')
what=sys.argv[1];K=float(sys.argv[2]) if len(sys.argv)>2 else 1
q=lambda a:int(a*K)
if what=='pilih':
    pos,t=(5.75,-32,6.2),(5.75,-1,4.9);tb(8)
    for n,on in(('pilih0',lambda k:0 if any(v in k for v in KOSONG) else 1),('pilih1',ALL)): go(n,pos,t,48,.8,on,0,q(1920),q(1080),24,.45)
    bpy.context.view_layer.update();J={}
    for f in range(3):
        for c in range(3):
            a=[wcv(sc,C,Vector(v)) for v in((X[c+1],-.12,Z(f)),(X[c+2],-.12,Z(f)+H-SL))];J[NAMES[f*3+c]]=[round(a[0].x,4),round(1-a[1].y,4),round(a[1].x,4),round(1-a[0].y,4)]
    g=wcv(sc,C,Vector((6.7,-6.2,.2)));J['kucing']=[round(g.x,4),round(1-g.y,4)];json.dump(J,open(R+'/work/still/pilih.json','w'))
if what=='kamar':
    tb(8)
    for f in range(3):
        for c in range(3):
            n=NAMES[f*3+c];x=X[c+1]+1.55;go('k'+n,(x,-2.0,Z(f)+1.5),(x,3,Z(f)+1.12),27,.95,ALL,2.15,q(1200),q(800),24,0,city=True)
if what=='bersama':
    go('atap',(12.9,-3.6,11.3),(4.4,2.4,9.75),30,.33,lambda k:0,0,q(1600),q(1000),24,.25,1.6,8.5)
    go('selasar',(11.0,-.86,Z(1)+1.5),(2.5,-.62,Z(1)+1.12),26,.12,lambda k:0,0,q(1600),q(1000),32,.5,2.4,4.5)
    go('halaman',(6.9,-10.6,.95),(9.4,-3.5,1.55),30,.42,lambda k:1 if k[0]=='k' else .6,0,q(1600),q(1000),24,.35,1.4,4.6)
    go('dapur',(3.2,-.75,1.75),(4.05,3,1.0),24,.95,ALL,2.15,q(1600),q(1000),32,0,city=True)
