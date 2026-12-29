import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from lib import *
m=mat('x');sc.gravity=(0,0,0)
for sd,(w,d,nx,ny,pf,hh) in enumerate(((.72,.48,72,48,14,.17),(.72,.48,72,48,11,.15),(.5,.5,54,54,14,.17))):
    v=[];f=[]
    for s in(0,1):
        for j in range(ny+1):
            for i in range(nx+1): v.append(((i/nx-.5)*w,(j/ny-.5)*d,s*.01+.003*math.sin(i*.7+j*.5+sd*2)))
    N=(nx+1)*(ny+1)
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i;q=(a,a+1,a+nx+2,a+nx+1);f.append(q[::-1]);f.append(tuple(N+t for t in q))
    B=[i for i in range(nx)]+[nx+j*(nx+1) for j in range(ny)]+[ny*(nx+1)+nx-i for i in range(nx)]+[(ny-j)*(nx+1) for j in range(ny)]
    for a,b in zip(B,B[1:]+B[:1]): f.append((a,b,N+b,N+a))
    o=obj('c',v,f,m,smooth=True);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data)
    md=o.modifiers.new('c','CLOTH');s=md.settings;s.quality=6;s.mass=.12;s.tension_stiffness=s.compression_stiffness=25;s.shear_stiffness=8;s.bending_stiffness=.25;s.air_damping=2;s.use_pressure=True;s.uniform_pressure_force=pf;md.point_cache.frame_end=40;sc.frame_end=40
    for fr in range(1,41): sc.frame_set(fr)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();co=np.array([q.co[:] for q in me.vertices]);fc=np.array([tuple(p.vertices) for p in me.polygons]);print('OK',sd,co.min(0),co.max(0))
    co-=(co.max(0)+co.min(0))/2;h=co[:,2].max();co[:,2]*=hh/2/h;co[:,2]=np.where(co[:,2]<0,co[:,2]*.75,co[:,2]);co[:,2]-=co[:,2].min();np.savez(f'{R}/work/bantal{sd}.npz',v=co,f=fc);bpy.data.objects.remove(o)
