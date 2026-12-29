import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import furn
from furn import *
from PIL import Image
OUT=R+'/work/panggang/';os.makedirs(OUT,exist_ok=True)
only=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='-' else None
IT={}
def add(n,fn,px=1024,lim=9000,rec=None,warna='#ffffff'): IT[n]=(fn,px,lim,rec,warna)
def mj(e): desk((0,0,0),0,e);laptop((.05,0,.735),.08,e);mug((.42,-.08,.735),e,'#8f4a33');prop('potted_plant_04',(-.42,.1,.735),0,.9,e)
def rk(e):
    k=M('kayu')
    for x in(-.4,.4): box((x-.012,-.15,0),(x+.012,.15,1.5),k,e,.004)
    box((-.4,.135,.06),(.4,.148,1.48),k,e,0)
    for i,z in enumerate((.06,.42,.78,1.14,1.48)):
        box((-.4,-.15,z),(.4,.15,z+.02),k,e,.004)
        if i<4: bukus(e,-.37 if i%2 else -.1,.42,z+.02,30+i,.0)
def rc(e): prop('side_table_01',(0,0,0),0,1.0,e);bpy.context.view_layer.update();h=max((o.matrix_world@Vector(c)).z for o in e.children_recursive if o.type=='MESH' for c in o.bound_box);ricecooker((0,-.02,h),e,'hitam')
def lt(e):
    for i in range(3): a=i*math.tau/3+.5;rod((.19*math.cos(a),.19*math.sin(a),0),(.02*math.cos(a),.02*math.sin(a),1.12),.013,M('kayu2'),e)
    cyl((0,0,1.12),.035,.05,M('kuning'),e,bev=.005);lathe([(.19,1.16),(.155,1.48)],kain('#efe6d2'),e,n=40);lathe([(.187,1.162),(.152,1.478)],kain('#efe6d2'),e,n=40);lathe([(.03*math.sin(q*math.pi/8),1.27-.04*math.cos(q*math.pi/8)) for q in range(9)],mat('bolam','#fff0d0',.3,emit=.0),e,n=14)
def ks(e): bed((0,0,0),0,e,'#e6e6e6','kayu','#b7a88a')
def lm(e): wardrobe((0,0,0),0,e,'kayu','kuning',.9,1.9,.52)
def kp(e): fan((0,0,0),0,e,'#e9e9e6')
add('kasur',ks,1024,9000,'kain#e6e6e6','#66745e');add('meja',mj,1024,14000);add('kursi',lambda e:chair((0,0,0),0,e),512,4000,'*','#ece8df');add('lemari',lm,1024,3000,'kayu','#cda77a');add('gantungan',lambda e:rackc((0,0,0),0,e),1024,9000);add('karpet',lambda e:cyl((0,0,.008),.75,.016,mat('anyam2',rough=1,tex='poly_wool_herringbone',scale=1.5,tint='#c4b9a3',bump=1.2,mix=.7),e,n=72,bev=.005),1024,3000);add('kipas',kp,512,9000,'kps','#e9e9e6');add('dispenser',lambda e:galon((0,0,0),e),512,5000);add('kulkas',lambda e:fridge((0,0,0),0,e),512,4000,'klk','#e2e3e1');add('rak',rk,1024,9000);add('ricecooker',rc,512,5000);add('tanaman',lambda e:prop('potted_plant_02',(0,0,0),0,1,e),1024,14000);add('ukulele',lambda e:prop('Ukulele_01',(0,0,0),(-.18,0,0),1.5,e),512,4000);add('kursimalas',lambda e:prop('mid_century_lounge_chair',(0,0,0),0,.74,e),1024,9000);add('lampu',lt,512,4000);add('oyen',lambda e:cat((0,0,0),0,e,1.15,False),1024,14000)
vl=bpy.context.view_layer
engine(64,64,1);sc.cycles.use_denoising=False;sc.render.bake.margin=6;sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.5
def img(n,px,nc=False): i=bpy.data.images.new(n,px,px,float_buffer=False);i.colorspace_settings.name='Non-Color' if nc else 'sRGB';return i
def arr(i): w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);return a.reshape(h,w,4)[::-1,:,:3]
import time
for n,(fn,px,lim,rec,warna) in IT.items():
    if only and n not in only: continue
    t0=time.time();e=empty(n);fn(e);vl.update();blades=set()
    for o in e.children_recursive:
        if o.name.startswith('baling'): blades={o,*o.children_recursive};bo=o
    ms=[o for o in e.children_recursive if o.type=='MESH'];dg=bpy.context.evaluated_depsgraph_get()
    tot=sum(len(o.evaluated_get(dg).data.polygons) for o in ms);L=[];PB=bo.matrix_world.translation.copy() if blades else None
    for o in ms:
        for md in list(o.modifiers):
            if md.type=='SUBSURF': o.modifiers.remove(md)
        np_=len(o.data.polygons)
        if tot>lim and np_>500 and not o.name.startswith('oymata'): d=o.modifiers.new('d','DECIMATE');d.ratio=max(.02,min(1,lim/tot*1.0))
    vl.update();dg=bpy.context.evaluated_depsgraph_get()
    for o in ms:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);
        while len(me.uv_layers)>1: me.uv_layers.remove(me.uv_layers[-1])
        (me.uv_layers[0] if me.uv_layers else me.uv_layers.new()).name='UV'
        q=link(bpy.data.objects.new('x',me));at=me.attributes.new('bl','INT','FACE');at.data.foreach_set('value',[1 if o in blades else 0]*len(me.polygons));L.append(q)
    for o in list(e.children_recursive): bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action='DESELECT')
    for q in L: q.select_set(True)
    vl.objects.active=L[0]
    if len(L)>1: bpy.ops.object.join()
    q=vl.objects.active;q.name=n+'_m';me=q.data
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.quads_convert_to_tris();bpy.ops.object.mode_set(mode='OBJECT')
    b=me.uv_layers.new(name='BAKE');me.uv_layers['UV'].active_render=True;me.uv_layers.active=b
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    ic,inr,ir,ia=img(n+'c',px),img(n+'n',px,True),img(n+'r',px,True),img(n+'a',px,True);nodes=[]
    isr=[bool(rec) and (rec=='*' or (m and m.name.startswith(rec))) for m in me.materials]
    for m in me.materials:
        if not m: continue
        nt=m.node_tree;tn=nt.nodes.get('BK') or nt.nodes.new('ShaderNodeTexImage');tn.name='BK';nt.nodes.active=tn;nodes.append(tn);bs=nt.nodes.get('Principled BSDF')
        if bs:
            for k in('Metallic','Transmission Weight','Coat Weight','Sheen Weight'):
                for l in list(bs.inputs[k].links): nt.links.remove(l)
                bs.inputs[k].default_value=0
    def bake(im,ty,s,**k):
        for tn in nodes: tn.image=im
        sc.cycles.samples=s;bpy.ops.object.bake(type=ty,margin=6,**k)
    bake(ic,'DIFFUSE',2,pass_filter={'COLOR'});bake(inr,'NORMAL',2);bake(ir,'ROUGHNESS',1);bake(ia,'AO',48)
    # penanda bagian yang boleh ganti warna
    c,a,ro,nr=arr(ic).copy(),arr(ia)[...,:1],arr(ir)[...,:1],arr(inr);idx=np.array([p.material_index for p in me.polygons]);mask=np.zeros((px,px),bool)
    if any(isr):
        from PIL import ImageDraw
        mi=Image.new('L',(px,px));dr=ImageDraw.Draw(mi);uv=np.array([l.uv[:] for l in me.uv_layers['BAKE'].data])
        for p in me.polygons:
            if isr[p.material_index]: dr.polygon([(uv[i][0]*px,(1-uv[i][1])*px) for i in p.loop_indices],fill=255,outline=255)
        mask=np.asarray(mi.filter(__import__('PIL.ImageFilter',fromlist=['x']).MaxFilter(7)))>0;lum=(c@[.3,.59,.11]);mu=lum[mask].mean();g=np.clip((lum/mu)*.86,0,1);c[mask]=g[mask][:,None]
    c=c*np.clip(a,0,1)**.55
    sv=lambda x,k,qq:(Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)).save(f'{OUT}{n}_{k}.webp',quality=qq,method=6))
    sv(c,'c',84);sv(nr,'n',80);orm=np.concatenate([np.ones_like(ro),ro,np.zeros_like(ro)],-1);Image.fromarray((np.clip(orm,0,1)*255).astype(np.uint8)).resize((px//2,px//2)).save(f'{OUT}{n}_r.webp',quality=75)
    # bahan akhir
    ims=[bpy.data.images.load(f'{OUT}{n}_{k}.webp') for k in 'cnr'];ims[1].colorspace_settings.name=ims[2].colorspace_settings.name='Non-Color'
    def fin(nm,col):
        m=bpy.data.materials.new(nm);m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF'];uvn=nt.nodes.new('ShaderNodeUVMap');uvn.uv_map='BAKE';T=[]
        for im in ims: t=nt.nodes.new('ShaderNodeTexImage');t.image=im;nt.links.new(uvn.outputs[0],t.inputs[0]);T.append(t)
        nt.links.new(T[0].outputs[0],bs.inputs['Base Color']);nmp=nt.nodes.new('ShaderNodeNormalMap');nmp.uv_map='BAKE';nt.links.new(T[1].outputs[0],nmp.inputs['Color']);nt.links.new(nmp.outputs[0],bs.inputs['Normal']);sp=nt.nodes.new('ShaderNodeSeparateColor');nt.links.new(T[2].outputs[0],sp.inputs[0]);nt.links.new(sp.outputs[1],bs.inputs['Roughness']);return m
    M0,M1=fin(n+'-tetap',None),fin(n+'-ganti',None);me.materials.clear();me.materials.append(M0);me.materials.append(M1);me.polygons.foreach_set('material_index',[int(isr[i]) if i<len(isr) else 0 for i in idx]);me.uv_layers.remove(me.uv_layers['UV']);q.parent=e
    if blades:
        sel=np.zeros(len(me.polygons),int);me.attributes['bl'].data.foreach_get('value',sel);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT');me.polygons.foreach_set('select',sel.astype(bool));bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.separate(type='SELECTED');bpy.ops.object.mode_set(mode='OBJECT')
        w=[o for o in sc.objects if o.name.startswith(n+'_m') and o!=q][0];w.name='kipas_baling';w.data.transform(Matrix.Translation(-PB));w.location=PB;w.parent=e
    bpy.context.view_layer.update();print('G',n,len(me.polygons),[round(x,2) for x in q.dimensions],round(time.time()-t0,1),flush=True)
    bpy.ops.object.select_all(action='DESELECT')
    for o in[e,*e.children_recursive]: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}{n}.glb',export_format='GLB',use_selection=True,export_image_format='WEBP',export_image_quality=82,export_yup=True,export_attributes=False)
    for o in[*e.children_recursive,e]: bpy.data.objects.remove(o)
print('TOTAL',sum(os.path.getsize(OUT+f) for f in os.listdir(OUT) if f.endswith('.glb'))/1e6)
