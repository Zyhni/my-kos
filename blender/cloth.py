from lib import *
# selimut di atas kasur 1.0 x 1.9 (alas kasur z .32 -> atas .55), kepala di +y
m=mat('x');box((-.5,-.95,.08),(.5,.95,.55),m,bev=.05,seg=4,name='k');fl=box((-3,-3,-.1),(3,3,0),m,bev=0)
bpy.ops.mesh.primitive_cube_add(size=1);lump=bpy.context.object;lump.scale=(.16,.5,.10);lump.location=(.1,-.3,.56);lump.modifiers.new('s','SUBSURF').levels=2
for o in list(sc.collection.objects): 
    md=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.012;o.collision.cloth_friction=12
nx,ny=84,84;W,H=1.62,1.5
v=[((i/nx-.5)*W+.06*math.sin(j*.3),-1.12+j/ny*H,.74+.05*math.sin(i*.35)*math.sin(j*.21+1)) for j in range(ny+1) for i in range(nx+1)]
f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
c=obj('c',v,f,m,smooth=True);c.rotation_euler=(0,0,.06);md=c.modifiers.new('c','CLOTH');s=md.settings;s.quality=8;s.mass=.35;s.tension_stiffness=12;s.compression_stiffness=12;s.shear_stiffness=6;s.bending_stiffness=1.2;s.air_damping=2;md.collision_settings.use_self_collision=True;md.collision_settings.self_distance_min=.006;md.collision_settings.distance_min=.006;md.point_cache.frame_end=90;sc.frame_end=90
for fr in range(1,91): sc.frame_set(fr)
dg=bpy.context.evaluated_depsgraph_get();e=c.evaluated_get(dg);me=e.to_mesh();co=np.array([c.matrix_world@q.co for q in me.vertices]);np.savez(R+'/work/selimut.npz',v=co,f=np.array(f));print('OK',co.min(0),co.max(0))
