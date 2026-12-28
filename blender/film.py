import sys;sys.path.insert(0,'/kerja/kos/work')
from build import *
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
NF=240
#  f   posisi            target           lensa  f    ev
KEYS=[(0,(-13,-36,11.5),(1.0,-2.2,5.6),46,.14,.1),(40,(-3,-36,8.8),(3.6,-2,5.4),46,.14,.1),(72,(7,-32,6.6),(5.75,-1.5,5.2),46,.13,.35),(100,(9.5,-29,6.6),(5.75,-1,5.0),45,.13,.55),(134,(5.75,-31,7.6),(5.75,-1,4.7),45,.13,.45),(156,(4.3,-13,2.6),(4.9,1,2.0),42,.5,.15),(178,(7.6,-12.5,4.7),(7.1,1,4.4),42,.55,.1),(200,(5.0,-11.5,7.7),(5.4,1,7.2),42,.55,.1),(222,(6.5,-6.6,5.2),(6.8,1.5,4.5),36,1.0,.05),(239,(6.85,-2.15,4.42),(6.85,3,3.86),25.5,2.8,0)]
def interp(f):
    ks=KEYS;i=max(0,min(len(ks)-2,max([j for j,k in enumerate(ks) if k[0]<=f]+[0])));v=[np.array([*k[1],*k[2],k[3],math.log(k[4]),k[5]]) for k in ks];t0,t1=ks[i][0],ks[i+1][0];u=(f-t0)/(t1-t0)
    def tan(j):
        if j==len(ks)-1: return np.zeros(9)
        if j==0: return .5*(v[1]-v[0])/(ks[1][0]-ks[0][0])
        a=(v[j]-v[j-1])/(ks[j][0]-ks[j-1][0]);b=(v[j+1]-v[j])/(ks[j+1][0]-ks[j][0]);return np.where(a*b>0,2*a*b/(a+b+1e-12),0)
    h=t1-t0;return (2*u**3-3*u*u+1)*v[i]+(u**3-2*u*u+u)*h*tan(i)+(3*u*u-2*u**3)*v[i+1]+(u**3-u*u)*h*tan(i+1)
ORD=['k303','201','k101','303','dapur','k201','tg1','101','k203','302','k302','bersama','tg0','203','k301','301','301g','k202','tg2','202','kdapur','kbersama']
def lerp(a,b,t): return tuple(x*(1-t)+y*t for x,y in zip(a,b))
def light(n,on=lambda k:1):
    """n: 0 siang .. 1 malam"""
    e=math.sin(min(1,n)*math.pi)       # senja di tengah
    sun.energy=2.7*(1-ss(0,.72,n))+.16*n;sun.color=lerp(lerp((1,.80,.58),(1,.42,.25),min(1,n*2)),(.45,.6,1),ss(.55,1,n));SUN.rotation_euler=(math.radians(52+22*min(1,n*1.4)),math.radians(8),math.radians(-38-14*n))
    BG.inputs[0].default_value=(*lerp(lerp((1,.78,.80),(1,.45,.55),e*.6),(.05,.11,.62),ss(.35,1,n)),1);BG.inputs[1].default_value=.42*(1-n)+.55*n
    CB.inputs['Base Color'].default_value=(*lerp(lerp(hexc('#ffb0c4')[:3],hexc('#ff7d8c')[:3],e*.7),hexc('#2443e0')[:3],ss(.3,1,n)),1)
    for k,(l,b,g) in LAMPS.items():
        a=on(k);l.energy=70*g*a
        if b: b.inputs['Emission Strength'].default_value=9*a+.02
    q=on('sign');SIGN.inputs['Emission Color'].default_value=hexc('#ffc21f');SIGN.inputs['Emission Strength'].default_value=2.2*q
    for w in KW: w.inputs['Emission Strength'].default_value=2.4*n
def setup(f):
    a=interp(f);C.data.lens=a[6];look(C,a[:3],a[3:6]);C.data.dof.use_dof=True;C.data.dof.aperture_fstop=math.exp(a[7]);C.data.dof.focus_distance=(Vector((5.75,-.6 if f<205 else 1.4,4.4))-C.location).length if f<150 else -float(a[1])+(1.3+.7*ss(205,232,f));sc.view_settings.exposure=float(a[8])
    n=ss(38,84,f)
    def on(k):
        if k=='sign': return ss(88,92,f)
        if k in('jalan','plang'): return ss(66,70,f)
        i=ORD.index(k)/len(ORD);t=60+i*34;return ss(t,t+2.5,f)
    light(n,on);o=2.15*ss(100,136,f);LL.rotation_euler=(0,0,-o);RR.rotation_euler=(0,0,o);kota(f>=136)
    b=mat('tumblr').node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value=8*ss(80,84,f)
def track():
    out=[]
    for f in range(NF):
        setup(f);bpy.context.view_layer.update();p=wcv(sc,C,Vector((5.75,-.5,4.4)) if f<140 else Vector(interp(f)[3:6]));out.append(round(p.x,4))
    json.dump(out,open(R+'/work/track.json','w'))
if __name__=='__main__':
    fr,w,h,s,out=eval(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];engine(w,h,s);sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.adaptive_threshold=.08;sc.cycles.light_sampling_threshold=.02;os.makedirs(R+'/work/'+out,exist_ok=True)
    import time
    for f in fr:
        p=f'{R}/work/{out}/{f:03d}.png'
        if os.path.exists(p): continue
        t=time.time();setup(f);sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t,1),flush=True)
