# simulasi selimut, bantal, dan handuk
import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from lib import *
what=sys.argv[1]
m=mat('x');box((-.5,-.95,.08),(.5,.95,.55),m,bev=.06,seg=5,name='k');box((-3,-3,-.1),(3,3,0),m,bev=0);box((-.52,.96,0),(.52,1.0,.9),m,bev=0)
def coll():
    for o in list(sc.collection.objects):
        if o.type=='MESH' and not o.get('c'): o['c']=1;o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.01;o.collision.cloth_friction=18
def sim(o,n,**k):
    md=o.modifiers.new('c','CLOTH');s=md.settings;s.quality=10
    for a,b in k.items(): setattr(s,a,b)
    q=md.collision_settings;q.use_self_collision=True;q.self_distance_min=.005;q.distance_min=.006;q.collision_quality=4;md.point_cache.frame_end=n;sc.frame_end=n
    for f in range(1,n+1): sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();co=np.array([o.matrix_world@v.co for v in me.vertices]);fc=np.array([tuple(p.vertices) for p in me.polygons]);print('OK',what,co.min(0),co.max(0),len(fc));return co,fc
if what=='selimut':
    coll();nx,ny=130,120;W,H=1.75,1.62;v=[((i/nx-.5)*W+.05*math.sin(j*.13)+.03*math.sin(j*.31+i*.05),-1.2+j/ny*H,.70+.07*math.sin(i*.17+1)*math.sin(j*.11+1)+.03*math.sin(i*.4+j*.23)) for j in range(ny+1) for i in range(nx+1)]
    # ujung atas dilipat balik
    v=[(x,y if y<.18 else .18-(y-.18),z if y<.18 else z+.06+.02*math.sin(x*9)) for x,y,z in v]
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];o=obj('c',v,f,m,smooth=True);o['c']=1;o.rotation_euler=(0,0,.05)
    co,fc=sim(o,80,mass=.5,tension_stiffness=15,compression_stiffness=15,shear_stiffness=5,bending_stiffness=3.0,air_damping=2)
elif what.startswith('bantal'):
    coll();sd=int(what[-1]);w,d=(.68,.44) if sd<2 else (.46,.46);nx,ny=(44,30) if sd<2 else (34,34);v=[];f=[]
    for s in(0,1):
        for j in range(ny+1):
            for i in range(nx+1): v.append(((i/nx-.5)*w,(j/ny-.5)*d+.62,.62+s*.012+.004*math.sin(i*.9+j*.7+sd*2)))
    N=(nx+1)*(ny+1)
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i;q=(a,a+1,a+nx+2,a+nx+1);f.append(q[::-1]);f.append(tuple(N+t for t in q))
    B=[i for i in range(nx)]+[nx+j*(nx+1) for j in range(ny)]+[ny*(nx+1)+nx-i for i in range(nx)]+[(ny-j)*(nx+1) for j in range(ny)]
    for a,b in zip(B,B[1:]+B[:1]): f.append((a,b,N+b,N+a))
    o=obj('c',v,f,m,smooth=True);o['c']=1;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data)
    co,fc=sim(o,45,mass=.25,tension_stiffness=20,compression_stiffness=20,shear_stiffness=8,bending_stiffness=.4,air_damping=4,use_pressure=True,uniform_pressure_force=3.2 if sd<2 else 4.0)
    co-=np.array([co[:,0].mean(),co[:,1].mean(),co[:,2].min()])
np.savez(f'{R}/work/{what}.npz',v=co,f=fc)
