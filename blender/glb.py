# perabot untuk penata kamar (three.js): bahan sederhana, sedikit poligon
import sys;sys.path.insert(0,'/kerja/kos/work')
import lib
_m=lib.mat
def mat2(name,col='#ffffff',rough=.6,tex=None,scale=1,tint=None,metal=0,emit=0,trans=0,coat=0,**k):
    if name in lib.MATS: return lib.MATS[name]
    m=_m(name,tint or col,rough,metal=metal);b=m.node_tree.nodes['Principled BSDF']
    if trans: b.inputs['Alpha'].default_value=.55;m.surface_render_method='BLENDED' if hasattr(m,'surface_render_method') else None
    if emit: b.inputs['Emission Color'].default_value=hexc(col);b.inputs['Emission Strength'].default_value=1
    if tex=='plywood':   # serat kayu lewat tekstur kecil
        nt=m.node_tree;n=nt.nodes.new('ShaderNodeTexImage');n.image=wood(tint);nt.links.new(n.outputs[0],b.inputs['Base Color']);m['uv']=1
    return m
from lib import *
W_={}
def wood(t):
    if t in W_: return W_[t]
    from PIL import Image
    a=np.asarray(Image.open(R+'/assets/t/plywood_Diffuse.jpg').convert('L').resize((256,256))).astype(float);a=a/a.mean();c=np.array([int(t[i:i+2],16) for i in(1,3,5)]);p=f'{R}/work/w{t[1:]}.jpg';Image.fromarray(np.clip(a[...,None]*c,0,255).astype(np.uint8)).save(p,quality=80);W_[t]=bpy.data.images.load(p);return W_[t]
lib.mat=mat2;mat=mat2
src=open(R+'/work/furn.py').read();g=dict(globals());g['mat']=mat2;src=src.replace('from lib import *','')
exec(compile(src,'furn','exec'),g);globals().update({k:v for k,v in g.items() if k not in('W_',)});mat=mat2
root=[]
def add(n,fn):
    e=empty(n);o=fn(e);root.append(e)
def P_(n,k,rot=0,s=1,**kw):
    def f(e): prop(n,(0,0,0),rot,s,e,**kw)
    add(k,f)
add('kasur',lambda e:bed((0,0,0),0,e,'#2443e0'))
def mj(e): desk((0,0,0),0,e);laptop((.05,0,.735),.08,e);mug((.4,-.05,.735),e)
add('meja',mj);add('kursi',lambda e:chair((0,0,0),0,e));add('lemari',lambda e:wardrobe((0,0,0),0,e,'putih'));add('gantungan',lambda e:rackc((0,0,0),0,e));add('karpet',lambda e:rug((0,0,0),.75,par=e));add('kipas',lambda e:fan((0,0,0),0,e));add('dispenser',lambda e:galon((0,0,0),e));add('kulkas',lambda e:fridge((0,0,0),0,e))
def rk(e):
    k=M('kayu')
    for x in(-.4,.4): box((x-.012,-.15,0),(x+.012,.15,1.5),k,e,.004)
    for i,z in enumerate((.06,.42,.78,1.14,1.48)):
        box((-.4,-.15,z),(.4,.15,z+.02),k,e,.004)
        if i<4: bukus(e,-.37 if i%2 else -.1,.42,z+.02,30+i,.0)
add('rak',rk)
def rc(e): box((-.3,-.2,0),(.3,.2,.5),M('kayu2'),e,.012);ricecooker((0,0,.5),e)
add('ricecooker',rc);P_('potted_plant_02','tanaman',0,1);P_('Ukulele_01','ukulele',(-.18,0,0),1.5)
add('oyen',lambda e:cat((0,0,0),0,e,1.15));P_('modern_arm_chair_01','kursimalas',0,.9)
def lt(e): lp=E('l',(0,0,0),0,e);cyl((0,0,.015),.14,.03,M('hitam'),lp,bev=.008,n=32);rod((0,0,0),(0,0,1.35),.012,M('hitam'),lp);lathe([(.2,1.18),(.12,1.5)],mat('kap','#ffd21f',.8,emit=.5),lp,n=36);cyl((0,0,1.32),.04,.1,mat('bola','#fff1cf',.4,emit=1),lp)
add('lampu',lt)
LIM=dict(selimut=1800,kucing=2600,tanaman=9000,ukulele=1800,kursimalas=3500)
vl=bpy.context.view_layer;vl.update()
def D_(o): return [o]+[y for c in o.children for y in D_(c)]
for e in root:
    keep=None
    for o in D_(e):
        if o.name.startswith('baling') and e.name=='kipas': keep=o
    dg=bpy.context.evaluated_depsgraph_get();grp={0:[],1:[]}
    blades=set(D_(keep)) if keep else set()
    ms=[o for o in D_(e) if o.type=='MESH']
    for o in ms:
        for md in list(o.modifiers):
            if md.type=='SUBSURF': md.levels=1
            if o.name.startswith('selimut') and md.type=='SOLIDIFY': o.modifiers.remove(md)
        lim=LIM.get('kucing' if e.name=='oyen' else e.name if e.name in LIM else 'selimut' if o.name.startswith('selimut') else '')
        if lim:
            tot=sum(len(q.data.polygons) for q in ms) if e.name!='kasur' else len(o.data.polygons)
            if tot>lim: d=o.modifiers.new('d','DECIMATE');d.ratio=lim/tot
    vl.update();dg=bpy.context.evaluated_depsgraph_get()
    for o in ms:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));T=o.matrix_world if o not in blades else keep.matrix_world.inverted()@o.matrix_world;me.transform(T)
        if not me.uv_layers or any(m and m.get('uv') for m in me.materials):
            l=me.uv_layers[0] if me.uv_layers else me.uv_layers.new()
            for p in me.polygons:
                ax=max(range(3),key=lambda i:abs(p.normal[i]));a,b=[i for i in range(3) if i!=ax]
                if any(m and m.get('uv') for m in me.materials):
                    for i in p.loop_indices: c=me.vertices[me.loops[i].vertex_index].co;l.data[i].uv=(c[a]*.9,c[b]*.9)
        q=bpy.data.objects.new('x',me);grp[1 if o in blades else 0].append(q)
    P=keep.matrix_world.translation.copy() if keep else None
    for o in D_(e): 
        if o!=e: bpy.data.objects.remove(o)
    for k,L in grp.items():
        if not L: continue
        for q in L: sc.collection.objects.link(q)
        bpy.ops.object.select_all(action='DESELECT')
        for q in L: q.select_set(True)
        vl.objects.active=L[0]
        for q in L:
            for i,l in enumerate(q.data.uv_layers): l.name='UV'
        if len(L)>1: bpy.ops.object.join()
        q=vl.objects.active;q.name=e.name+('_baling' if k else '_m');q.parent=e
        if k: q.location=P
        print('G',q.name,len(q.data.polygons),[round(x,2) for x in q.dimensions],flush=True)
for o in list(sc.objects):
    if o.type not in('MESH','EMPTY') : bpy.data.objects.remove(o)
for im in bpy.data.images:
    if im.size[0]>512: im.scale(512,int(512*im.size[1]/im.size[0]))
for m in bpy.data.materials:   # buang peta normal & roughness supaya ringan
    if not m.use_nodes: continue
    b=m.node_tree.nodes.get('Principled BSDF')
    if b:
        for k in('Normal','Roughness','Metallic'):
            for l in list(b.inputs[k].links): m.node_tree.links.remove(l);b.inputs['Roughness'].default_value=.6;b.inputs['Metallic'].default_value=0
bpy.ops.export_scene.gltf(filepath=R+'/work/perabot.glb',export_format='GLB',export_image_format='JPEG',export_jpeg_quality=80,export_apply=False,export_yup=True)
print('SIZE',os.path.getsize(R+'/work/perabot.glb')/1e6)
