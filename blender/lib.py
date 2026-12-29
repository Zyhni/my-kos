import bpy,bmesh,os,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
R='/kerja/kos'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;rnd=random.Random(7)
def hexc(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def link(o,par=None):
    sc.collection.objects.link(o)
    if par: o.parent=par
    return o
def empty(n,loc=(0,0,0),par=None):
    o=link(bpy.data.objects.new(n,None),par);o.location=loc;return o
MATS={}
def mat(name,col='#ffffff',rough=.6,tex=None,scale=1,tint=None,metal=0,bump=.5,emit=0,sheen=0,sat=1,trans=0,coat=0,mix=1):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];L=nt.links.new
    b.inputs['Base Color'].default_value=hexc(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if coat: b.inputs['Coat Weight'].default_value=coat
    if trans: b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=hexc(col);b.inputs['Emission Strength'].default_value=emit
    if tex:
        g=nt.nodes.new('ShaderNodeNewGeometry') if False else nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3;L(g.outputs['Object'],mp.inputs[0])
        def im(k,nc=True):
            p=f'{R}/assets/t2/{tex}_{k}.jpg'
            if not os.path.exists(p): p=f'{R}/assets/t/{tex}_{k}.jpg'
            if not os.path.exists(p): return None
            n=nt.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(p,check_existing=True);n.projection='BOX';n.projection_blend=.1
            if nc:n.image.colorspace_settings.name='Non-Color'
            L(mp.outputs[0],n.inputs[0]);return n
        d=im('Diffuse',False)
        if d:
            hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;L(d.outputs[0],hs.inputs['Color']);out=hs.outputs[0]
            if tint:
                bw=nt.nodes.new('ShaderNodeRGBToBW');L(d.outputs[0],bw.inputs[0]);px=np.empty(d.image.size[0]*d.image.size[1]*4,np.float32);d.image.pixels.foreach_get(px);avg=float((px.reshape(-1,4)[:,:3]**2.2).mean())
                mr=nt.nodes.new('ShaderNodeMath');mr.operation='DIVIDE';mr.inputs[1].default_value=max(avg,.02);L(bw.outputs[0],mr.inputs[0])
                mm=nt.nodes.new('ShaderNodeMix');mm.data_type='RGBA';mm.inputs['Factor'].default_value=mix;mm.inputs[6].default_value=(1,1,1,1);L(mr.outputs[0],mm.inputs[7])
                mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs['Factor'].default_value=1;mu.inputs[7].default_value=hexc(tint);L(mm.outputs[2],mu.inputs[6]);out=mu.outputs[2]
            L(out,b.inputs['Base Color'])
        r=im('Rough')
        if r:
            mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=max(.05,rough-.25);mr.inputs[4].default_value=min(1,rough+.25);L(r.outputs[0],mr.inputs[0]);L(mr.outputs[0],b.inputs['Roughness'])
        n=im('nor_gl')
        if n: nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=bump;L(n.outputs[0],nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal'])
    MATS[name]=m;return m
def pic(name,path,emit=0,rough=.6):
    if name in MATS: return MATS[name]
    m=mat(name,rough=rough);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(path);nt.links.new(n.outputs[0],b.inputs['Base Color'])
    if emit: nt.links.new(n.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def obj(name,v,f,m=None,par=None,smooth=False,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(x) for x in v],[],f)
    if uv is not None:
        l=me.uv_layers.new()
        for p in me.polygons:
            for i in p.loop_indices: l.data[i].uv=uv[me.loops[i].vertex_index]
    o=link(bpy.data.objects.new(name,me),par)
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def box(a,b,m,par=None,bev=.006,name='b',seg=2):
    a,b=[min(x,y) for x,y in zip(a,b)],[max(x,y) for x,y in zip(a,b)];c=[(x+y)/2 for x,y in zip(a,b)];h=[(y-x)/2 for x,y in zip(a,b)]
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=2);bmesh.ops.scale(bm,vec=h,verts=bm.verts)
    bv=min(bev,min(h)*.9)
    if bv>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bv,segments=seg,profile=.6,affect='EDGES')
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new(name,me),par);o.location=c;me.materials.append(m)
    for p in me.polygons: p.use_smooth=bv>.012
    return o
def cyl(c,r,h,m,par=None,ax='z',n=24,r2=None,bev=0,name='c'):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=bev,segments=3,affect='EDGES')
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new(name,me),par);o.location=c;me.materials.append(m)
    if ax=='x': o.rotation_euler=(0,math.pi/2,0)
    if ax=='y': o.rotation_euler=(math.pi/2,0,0)
    me.shade_smooth()
    try: me.set_sharp_from_angle(angle=.7)
    except Exception: pass
    return o
def rod(p,q,r,m,par=None,n=10):
    p,q=Vector(p),Vector(q);o=cyl((p+q)/2,r,(q-p).length,m,par,n=n);o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();return o
def lathe(prof,m,par=None,loc=(0,0,0),n=32,name='l'):
    v=[];f=[]
    for r,z in prof:
        for i in range(n): a=i/n*math.tau;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    o=obj(name,v,f,m,par,True);o.location=loc;return o
def sheet(w,h,m,par=None,amp=.03,waves=6,nx=90,nz=16,loc=(0,0,0),flare=.35,name='cur',seed=0):
    v=[];uv=[]
    for j in range(nz+1):
        t=j/nz
        for i in range(nx+1):
            s=i/nx;a=amp*(1-flare+flare*(1-t)*2);y=a*math.sin(s*waves*math.tau+seed+.5*math.sin(s*9+seed))*(1+.25*math.sin(t*4+s*20));v.append(((s-.5)*w,y,t*h));uv.append((s,t))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    o=obj(name,v,f,m,par,True,uv);o.location=loc;return o
PROTO={}
def prop(n,loc,rot=0,s=1,par=None,tint=None,only=None,lod=None):
    """tempatkan model Poly Haven (alas di z=0, pusat di xy)"""
    key=(n,tint,only)
    if key not in PROTO:
        b4=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{R}/assets/m/{n}/{n}.gltf');new=[o for o in bpy.data.objects if o not in b4];ms=sorted([o for o in new if o.type=='MESH'],key=lambda o:o.name);ms=ms if only is None else [ms[only]]
        bpy.context.view_layer.update();P=[]
        for o in ms:
            me=o.data.copy();me.transform(o.matrix_world);P.append(me)
        for o in new: bpy.data.objects.remove(o)
        co=np.concatenate([np.array([v.co[:] for v in me.vertices]) for me in P]);lo,hi=co.min(0),co.max(0);T=Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))
        for me in P:
            me.transform(T)
            if tint:
                for i,m in enumerate(me.materials):
                    m=m.copy();me.materials[i]=m;b=m.node_tree.nodes.get('Principled BSDF')
                    if b:
                        for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
                        b.inputs['Base Color'].default_value=hexc(tint)
        PROTO[key]=(P,hi-lo)
    P,d=PROTO[key];e=empty(n,loc,par);e.rotation_euler=(0,0,rot) if isinstance(rot,(int,float)) else rot;e.scale=(s,)*3
    for me in P: link(bpy.data.objects.new(n,me),e)
    e['dim']=[float(x) for x in d];return e
def area(n,p,t,sx,sy,e,col=(1,1,1),par=None):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=link(bpy.data.objects.new(n,l),par);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def point(n,p,e,col=(1,.72,.42),r=.06,par=None):
    l=bpy.data.lights.new(n,'POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=link(bpy.data.objects.new(n,l),par);o.location=p;return o
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
def engine(w,h,spp,out=None):
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=2;c.transmission_bounces=4;c.transparent_max_bounces=8;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.04
    sc.render.use_persistent_data=True;c.denoising_prefilter='ACCURATE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.image_settings.file_format='PNG';sc.render.resolution_x=w;sc.render.resolution_y=h
def cam(n='cam',lens=50):
    c=link(bpy.data.objects.new(n,bpy.data.cameras.new(n)));c.data.lens=lens;c.data.sensor_width=36;sc.camera=c;return c
def look(c,p,t): c.location=p;c.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()

def _src(m):
    b=m.node_tree.nodes['Principled BSDF'];l=b.inputs['Base Color'].links;nt=m.node_tree
    if l: return b,l[0].from_socket
    n=nt.nodes.new('ShaderNodeRGB');n.outputs[0].default_value=b.inputs['Base Color'].default_value;return b,n.outputs[0]
def kotor(m,amt=.45,col='#4a4238',sx=5,sz=.35,lo=.48,hi=.8,var=.12):
    """noda aliran air & warna tidak rata, supaya cat tembok tidak polos"""
    if m.get('ktr'): return m
    m['ktr']=1;nt=m.node_tree;L=nt.links.new;b,src=_src(m);g=nt.nodes.new('ShaderNodeNewGeometry')
    def ns(sc_,d=4,r=.6):
        mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;L(g.outputs['Position'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=d;n.inputs['Roughness'].default_value=r;L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def rmp(x,a,c,t):
        r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=a;r.inputs[2].default_value=c;r.inputs[4].default_value=t;L(x,r.inputs[0]);return r.outputs[0]
    a=rmp(ns((sx,sx,sz)),lo,hi,1);c=rmp(ns((.7,.7,.9),5,.65),.38,.72,1);mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';L(a,mu.inputs[0]);L(c,mu.inputs[1]);k=nt.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=amt;L(mu.outputs[0],k.inputs[0])
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';L(k.outputs[0],x.inputs['Factor']);L(src,x.inputs[6]);x.inputs[7].default_value=hexc(col)
    h=nt.nodes.new('ShaderNodeHueSaturation');v=nt.nodes.new('ShaderNodeMapRange');v.inputs[1].default_value=.3;v.inputs[2].default_value=.7;v.inputs[3].default_value=1-var;v.inputs[4].default_value=1+var*.6;L(ns((.45,.45,.45),3),v.inputs[0]);L(v.outputs[0],h.inputs['Value']);L(x.outputs[2],h.inputs['Color']);L(h.outputs[0],b.inputs['Base Color']);return m
def scatter(n,pts,par=None,only=None,zs=None):
    """banyak salinan ringan (mesh dipakai bersama)"""
    out=[]
    for x,y,z,r,s,k in pts: out.append(prop(n,(x,y,z),r,s,par,only=k))
    return out
