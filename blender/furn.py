from lib import *
P=R+'/assets/p/'
def M(k):
    d=dict(
    kayu=lambda:mat('kayu',rough=.5,tex='plywood',scale=.9,tint='#c98f56',bump=.3),kayu2=lambda:mat('kayu2',rough=.45,tex='plywood',scale=.9,tint='#8a5230',bump=.3),putih=lambda:mat('putih','#f3f0ea',.45),hitam=lambda:mat('hitam','#17171b',.4),besi=lambda:mat('besi','#c9ccd2',.25,metal=1),besih=lambda:mat('besih','#22242a',.4,metal=.6),
    biru=lambda:mat('biru','#2443e0',.4),pink=lambda:mat('pink','#ffb3c7',.45),kuning=lambda:mat('kuning','#ffc814',.4),tomat=lambda:mat('tomat','#ff5a3c',.45),oranye=lambda:mat('oranye','#f47a1f',.4),
    seprai=lambda:mat('seprai',rough=.9,tex='cotton_jersey',scale=3,tint='#f4efe8',sheen=.3),plastik=lambda:mat('plastik','#eceff5',.3),galon=lambda:mat('galon','#6fb6f2',.12,trans=.75),kaca=lambda:mat('kaca','#ffffff',.03,trans=1),hijau=lambda:mat('hijau','#3fa564',.5))
    return MATS.get(k) or d[k]()
def kain(col): return mat('kain'+col,rough=.92,tex='waffle_pique_cotton',scale=2.2,tint=col,sheen=.5,bump=.8)
def kaos(col): return mat('kaos'+col,rough=.95,tex='cotton_jersey',scale=5,tint=col,sheen=.3)
def E(n,loc,rot,par): e=empty(n,loc,par);e.rotation_euler=(0,0,rot);return e
_S=np.load(R+'/work/selimut.npz')
def pillow(e,c,m,w=.6,d=.4,h=.15,tilt=.0,rz=0):
    n=20;v=[];f=[]
    for s in(1,-1):
        for j in range(n+1):
            for i in range(n+1):
                x,y=i/n*2-1,j/n*2-1;p=(max(0,1-abs(x)**3.2)*max(0,1-abs(y)**3.2))**.55;k=1-.07*(x*x*(1-y*y)+y*y*(1-x*x))*0-.06*(1-x*x)*abs(y)**4-.06*(1-y*y)*abs(x)**4
                v.append((x*w/2*k,y*d/2*k,s*h/2*p*(1+.10*math.sin(3*x+2*y+w*20))))
    N=(n+1)**2
    for q in(0,1):
        for j in range(n):
            for i in range(n): a=q*N+j*(n+1)+i;t=(a,a+1,a+n+2,a+n+1);f.append(t if q==0 else t[::-1])
    o=obj('bantal',v,f,m,e,True);o.location=c;o.rotation_euler=(tilt,0,rz);return o
def bed(loc,rot=0,par=None,col='#2443e0',frame='kayu',pil='#ffb3c7',blanket=True):
    e=E('kasur',loc,rot,par);k=M(frame);w,l=.52,1.0
    box((-w,-l,.14),(w,l,.24),k,e,.012);box((-w,l-.04,.0),(w,l,.82),k,e,.012);box((-w,-l,0),(w,-l+.035,.34),k,e,.012)
    for x in(-w+.03,w-.03): box((x-.025,-l+.02,0),(x+.025,-l+.07,.2),k,e)
    box((-.5,-.95,.24),(.5,.95,.47),M('seprai'),e,.05,seg=4)
    if blanket:
        v=_S['v'].copy();v[:,2]-=.075;v[:,2]=np.maximum(v[:,2],.1);o=obj('selimut',v,[tuple(int(i) for i in q) for q in _S['f'] if min(v[i][1] for i in q)>-.945],kain(col),e,True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.016
    pillow(e,(-.03,.68,.545),kaos('#f7f2ea'),.66,.42,.17,.16)
    if pil: pillow(e,(.06,.56,.66),kaos(pil),.42,.36,.15,.75,.15)
    return e
def desk(loc,rot=0,par=None,w=1.1,d=.52,top='kayu',leg='besih'):
    e=E('meja',loc,rot,par);box((-w/2,-d/2,.70),(w/2,d/2,.735),M(top),e,.008)
    for x in(-w/2+.05,w/2-.05):
        for y in(-d/2+.05,d/2-.05): rod((x,y,0),(x,y,.7),.016,M(leg),e)
        rod((x,-d/2+.05,.12),(x,d/2-.05,.12),.012,M(leg),e)
    box((w/2-.42,-d/2+.03,.56),(w/2-.07,d/2-.03,.69),M('putih'),e);box((w/2-.29,-d/2+.012,.62),(w/2-.2,-d/2+.03,.635),M('besih'),e,.004);return e
def chair(loc,rot=0,par=None,col='#ffc814'):
    """kursi belajar: menghadap -y"""
    e=E('kursi',loc,rot,par);m=mat('krs'+col,col,.4);k=M('besih')
    v=[];n=10
    prof=[(-.20,.455),(-.17,.44),(0,.43),(.14,.44),(.19,.49),(.215,.58),(.235,.72),(.25,.84)]
    for j,(y,z) in enumerate(prof):
        for i in range(n+1): s=i/n*2-1;ww=.21-.02*(j>5)*(j-5);v.append((s*ww,y-(.05*s*s if j>4 else 0),z+(.025*s*s if j<5 else 0)))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(len(prof)-1) for i in range(n)]
    o=obj('dudukan',v,f,m,e,True);o.modifiers.new('s','SOLIDIFY').thickness=.014;o.modifiers.new('b','SUBSURF').render_levels=2
    for x in(-1,1):
        for y in(-1,1): rod((x*.13,y*.11,.43),(x*.2,y*.19,0),.012,k,e)
    return e
def wardrobe(loc,rot=0,par=None,col='putih',knob='kuning',w=.9,h=1.85,d=.52,open=.0):
    e=E('lemari',loc,rot,par);m=M(col);box((-w/2,-d/2+.02,.06),(w/2,d/2,h),m,e,.01);box((-w/2+.03,-d/2+.05,0),(w/2-.03,d/2-.02,.07),M('hitam'),e)
    for s in(-1,1): box((s*.004,-d/2,.09),(s*(w/2-.004),-d/2+.022,h-.02),m,e,.006);cyl((s*.05,-d/2-.014,h*.52),.016,.03,M(knob),e,'y')
    return e
def rug(loc,r=.75,cols=('#ffb3c7','#fff4ea','#ff5a3c'),par=None,z=.0):
    e=E('karpet',loc,0,par)
    for i,c in enumerate(cols): 
        q=r*(1-i*.3);o=lathe([(0,.012+i*.0025),(q*.97,.012+i*.0025),(q,.006+i*.0025),(q,0)],kain(c),e,n=64)
    return e
def rugr(loc,w,d,col,par=None,rot=0): e=E('karpet',loc,rot,par);box((-w/2,-d/2,0),(w/2,d/2,.014),kain(col),e,.006);return e
def lamp(loc,rot=0,par=None,col='#ff5a3c',on=0):
    e=E('lampu',loc,rot,par);m=mat('lmp'+col,col,.35);cyl((0,0,.012),.075,.024,m,e,bev=.006,n=32);rod((0,0,.02),(-.05,0,.24),.008,m,e);rod((-.05,0,.24),(.08,0,.40),.008,m,e)
    s=lathe([(.022,.05),(.03,.045),(.085,-.06),(.082,-.06),(.028,.035)],m,e,(.10,0,.385));s.rotation_euler=(0,-.35,0);b=lathe([(0,-.045),(.022,-.03),(.024,-.01),(.012,.02)],mat('bohlam','#ffd9a0',.3,emit=on or .0),e,(.10,0,.385));b.rotation_euler=(0,-.35,0);return e
def fan(loc,rot=0,par=None,col='#7fb4ff',h=1.05):
    e=E('kipas',loc,rot,par);m=mat('kps'+col,col,.35);g=M('besi');cyl((0,0,.02),.17,.04,m,e,bev=.012,n=40);cyl((0,0,h/2),.016,h,g,e);H=empty('kepala',(0,-.03,h),e);cyl((0,.07,0),.05,.13,m,H,'y',bev=.01)
    for y,s in((-.035,1),(.03,1)):
        for r in(.205,.14,.07):
            n=48;R0=.0032;v=[];f=[]
            for i in range(n):
                a=i/n*math.tau
                for j in range(5): b=j/5*math.tau;v.append(((r+R0*math.cos(b))*math.cos(a),y+R0*math.sin(b)-(.03*(1-r/.2) if y<0 else 0),(r+R0*math.cos(b))*math.sin(a)))
            for i in range(n):
                for j in range(5): f.append((i*5+j,((i+1)%n)*5+j,((i+1)%n)*5+(j+1)%5,i*5+(j+1)%5))
            obj('g',v,f,g,H,True)
        for i in range(28): a=i/28*math.tau;rod((.03*math.cos(a),y-(.03 if y<0 else 0),.03*math.sin(a)),(.205*math.cos(a),y,.205*math.sin(a)),.0014,g,H,5)
    B=empty('baling',(0,0,0),H);bl=mat('bal'+col,col,.25,trans=.35)
    for k in range(3):
        a0=k*math.tau/3;v=[];n=8
        for j in range(n+1):
            r=.03+.155*j/n;wd=.35+1.5*math.sin(j/n*2.4)**1.2*.55
            for i in range(5): a=a0+(i/4-.5)*wd;v.append((r*math.cos(a),(i/4-.5)*.035,r*math.sin(a)))
        obj('bl',v,[(j*5+i,j*5+i+1,(j+1)*5+i+1,(j+1)*5+i) for j in range(n) for i in range(4)],bl,B,True)
    cyl((0,-.015,0),.032,.05,m,H,'y',bev=.008);return e
def shelf(loc,rot=0,par=None,w=.8,books=1,seed=1,m='kayu'):
    """rak dinding; punggung di y=0, menonjol ke -y"""
    e=E('rak',loc,rot,par);box((-w/2,-.2,0),(w/2,0,.022),M(m),e,.004)
    for x in(-w/2+.1,w/2-.1): box((x-.01,-.16,-.12),(x+.01,0,0),M('besih'),e,.004)
    if books: bukus(e,-w/2+.05,w*.55,.022,seed)
    return e
def bukus(e,x,w,z,seed=1,y=-.09):
    r=random.Random(seed);x1=x+w;cs=['#2443e0','#ffb3c7','#ffc814','#ff5a3c','#f3efe6','#14205e','#5aa7d6','#d9437a']
    while x<x1:
        t=r.uniform(.016,.042);h=r.uniform(.17,.245);d=r.uniform(.12,.155);c=r.choice(cs);o=box((x,y-d/2,z),(x+t*.94,y+d/2,z+h),mat('bk'+c,c,.6),e,.003)
        box((x+.002,y-d/2-.0008,z+h*.72),(x+t*.94-.002,y-d/2+.001,z+h*.8),M('putih'),e,0);x+=t
    o=box((x+.012,y-.07,z),(x+.04,y+.07,z+.2),mat('bk'+cs[0],cs[0],.6),e,.003);o.rotation_euler=(0,-.18,0)
def frame(loc,path,w,h,par=None,rot=0,fr='putih',tape=False):
    """gambar di dinding menghadap -y"""
    e=E('poster',loc,rot,par);m=pic('pc'+path,P+path+'.png');obj('p',[(-w/2,-.012,-h/2),(w/2,-.012,-h/2),(w/2,-.012,h/2),(-w/2,-.012,h/2)],[(0,1,2,3)],m,e,uv=[(0,0),(1,0),(1,1),(0,1)])
    if fr:
        t=.018
        for a,b in(((-w/2-t,-.024,-h/2-t),(w/2+t,0,-h/2)),((-w/2-t,-.024,h/2),(w/2+t,0,h/2+t)),((-w/2-t,-.024,-h/2),(-w/2,0,h/2)),((w/2,-.024,-h/2),(w/2+t,0,h/2))): box(a,b,M(fr),e,.003)
    return e
def laptop(loc,rot=0,par=None,emit=1.6):
    e=E('laptop',loc,rot,par);k=mat('lap','#b9bdc6',.3,metal=.8);box((-.165,-.115,0),(.165,.115,.014),k,e,.005);box((-.14,-.02,.0142),(.14,.09,.0155),M('hitam'),e,.001);s=E('l',(0,.115,.012),0,e);s.rotation_euler=(-.28,0,0);box((-.165,-.004,0),(.165,.004,.215),k,s,.004);obj('s',[(-.157,-.0055,.01),(.157,-.0055,.01),(.157,-.0055,.206),(-.157,-.0055,.206)],[(0,1,2,3)],pic('layar',P+'layar.png',emit),s,uv=[(0,0),(1,0),(1,1),(0,1)]);return e
def monitor(loc,rot=0,par=None,emit=2.5):
    e=E('mon',loc,rot,par);box((-.31,-.012,.1),(.31,.012,.46),M('hitam'),e,.006);obj('s',[(-.3,-.0135,.11),(.3,-.0135,.11),(.3,-.0135,.45),(-.3,-.0135,.45)],[(0,1,2,3)],pic('game',P+'game.png',emit),e,uv=[(0,0),(1,0),(1,1),(0,1)]);box((-.02,0,0),(.02,.03,.2),M('hitam'),e);box((-.11,-.07,0),(.11,.08,.012),M('hitam'),e);return e
def mug(loc,par=None,col='#ff5a3c'): 
    m=mat('mug'+col,col,.25,coat=.5);return lathe([(0,.002),(.036,.002),(.038,.01),(.038,.09),(.034,.09),(.033,.012),(0,.012)],m,par,loc)
def ricecooker(loc,par=None,col='pink'):
    e=E('rice',loc,0,par);lathe([(0,0),(.11,0),(.125,.02),(.13,.12),(.125,.17),(.13,.175),(.125,.19),(.08,.225),(0,.23)],M('putih'),e,n=40);lathe([(.1305,.05),(.1315,.06),(.1315,.11),(.1305,.12)],M(col),e,n=40);cyl((0,0,.245),.02,.03,M('hitam'),e,bev=.006);box((-.03,-.14,.03),(.03,-.12,.1),M('hitam'),e,.006);return e
def galon(loc,par=None):
    e=E('galon',loc,0,par);box((-.15,-.15,0),(.15,.15,.86),M('putih'),e,.03,seg=4);box((-.11,-.155,.5),(.11,-.13,.72),M('hitam'),e,.01)
    for x,c in((-.05,'tomat'),(.05,'biru')): box((x-.015,-.18,.62),(x+.015,-.14,.66),M(c),e,.005)
    lathe([(.03,.84),(.035,.9),(.13,.95),(.137,.98),(.13,1.05),(.137,1.08),(.13,1.15),(.137,1.2),(.13,1.27),(.09,1.3),(0,1.305)],M('galon'),e,n=40);return e
def fridge(loc,rot=0,par=None,col='#ffb3c7'):
    e=E('kulkas',loc,rot,par);m=mat('klk'+col,col,.25,coat=.6);box((-.28,-.27,.05),(.28,.27,1.45),m,e,.035,seg=4);box((-.282,-.276,.98),(.282,-.262,.99),M('hitam'),e,0)
    for a,b in((.62,.92),(1.03,1.2)): box((-.24,-.30,a),(-.215,-.27,b),M('besi'),e,.006)
    return e
def shirt(loc,col,par=None,rot=0,s=1,hang=True,seed=0):
    O=[(-.10,.0),(-.24,-.05),(-.34,-.20),(-.25,-.26),(-.21,-.20),(-.215,-.62),(.215,-.62),(.21,-.20),(.25,-.26),(.34,-.20),(.24,-.05),(.10,0),(.05,-.045),(-.05,-.045)]
    bm=bmesh.new();vs=[bm.verts.new((x*s,0,z*s)) for x,z in O];bm.faces.new(vs);bmesh.ops.triangulate(bm,faces=bm.faces[:]);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=5,use_grid_fill=True)
    ex=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]);
    for q in ex['geom']:
        if isinstance(q,bmesh.types.BMVert): q.co.y+=.001
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    for v in bm.verts:
        x,z=v.co.x/s,-v.co.z/s;side=1 if v.co.y>0 else -1;v.co.y=side*.022*s*max(0,1-(abs(x)/.24)**2)*(1 if abs(x)<.24 else 0)+.02*s*math.sin(x*22+seed)*min(1,z*1.8)+.004*side
    me=bpy.data.meshes.new('kaos');bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('kaos',me),par);o.location=loc;o.rotation_euler=(0,0,rot);me.materials.append(kaos(col));me.shade_smooth()
    if hang: k=M('besi');rod((-.17*s,0,-.05*s),(0,0,.03*s),.003,k,o,6);rod((.17*s,0,-.05*s),(0,0,.03*s),.003,k,o,6);rod((0,0,.03*s),(0,0,.09*s),.003,k,o,6)
    return o
def rackc(loc,rot=0,par=None,cols=('#2443e0','#ffc814','#f3efe6','#ff5a3c','#14205e','#ffb3c7')):
    e=E('gantungan',loc,rot,par);k=M('besih')
    for x in(-.42,.42): rod((x,0,.03),(x,0,1.5),.012,k,e);rod((x,-.2,.02),(x,.2,.02),.012,k,e)
    rod((-.42,0,1.48),(.42,0,1.48),.012,k,e);rod((-.42,0,.18),(.42,0,.18),.01,k,e)
    for i,c in enumerate(cols): shirt((-.3+i*.12,0,1.40),c,e,math.pi/2+.12*math.sin(i*3),.95,seed=i)
    return e
def basket(loc,par=None,col='pink'):
    e=E('ember',loc,0,par);lathe([(0,.01),(.13,.01),(.17,.36),(.18,.37),(.18,.385),(.16,.385),(.125,.03),(0,.03)],M(col),e,n=36);pillow(e,(.0,0,.36),kaos('#2443e0'),.3,.26,.14,.3,.5);pillow(e,(.03,.04,.40),kaos('#f3efe6'),.22,.2,.1,-.3,.2);return e
def lights(pts,par=None,col='#ffcf87',emit=9,sag=.12,n=9,r=.014,wire='hitam'):
    e=E('tumblr',(0,0,0),0,par);O=[]
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b);q=[a.lerp(b,i/n)+Vector((0,0,-sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
        for u,v in zip(q,q[1:]): rod(u,v,.0025,M(wire),e,5)
        for u in q[:-1]: O.append(cyl(u+Vector((0,0,-.02)),r,r*2.2,mat('tumblr',col,.4,emit=emit),e,n=10,bev=r*.4))
    return e
def cat(loc,rot=0,par=None,s=1.0):
    k='oyen'
    e=prop('concrete_cat_statue',loc,rot,s,par,tint='#f08a24')
    for o in e.children:
        for m in o.data.materials:
            if m.get('ok'): continue
            m['ok']=1;nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='Z';w.inputs['Scale'].default_value=14;w.inputs['Distortion'].default_value=2.4;w.inputs['Detail'].default_value=1;nt.links.new(tc.outputs['Object'],w.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[0].color=hexc('#c05a0c');r.color_ramp.elements[1].position=.6;r.color_ramp.elements[1].color=hexc('#f59a3a');nt.links.new(w.outputs[1],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
            for l in list(b.inputs['Roughness'].links): nt.links.remove(l)
            b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.6
    return e
def sandal(loc,rot,col,par=None):
    e=E('sandal',loc,rot,par);m=mat('sd'+col,col,.6)
    for s in(-1,1):
        v=[];n=20
        for z in(0,.018):
            for i in range(n): a=i/n*math.tau;y=.13*math.sin(a);v.append((s*.055+.043*math.cos(a)*(1+.18*math.sin(a)),y,z))
        obj('s',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,e);rod((s*.055,.075,.018),(s*.055-.038,-.02,.045),.007,M('putih'),e,6);rod((s*.055,.075,.018),(s*.055+.038,-.02,.045),.007,M('putih'),e,6)
    return e

def bike(loc,rot=0,par=None,col='#ff5a3c'):
    e=E('sepeda',loc,rot,par);m=mat('spd'+col,col,.3,coat=.6);k=M('hitam');g=M('besi')
    for x in(-.52,.52):
        bpy.ops.mesh.primitive_torus_add(major_radius=.31,minor_radius=.018,major_segments=48,minor_segments=8);o=bpy.context.object;o.data.materials.append(k);o.parent=e;o.location=(x,0,.33);o.rotation_euler=(math.pi/2,0,0);o.data.shade_smooth()
        for i in range(12): a=i*math.pi/6;rod((x,0,.33),(x+.3*math.cos(a),0,.33+.3*math.sin(a)),.0025,g,e,4)
    P=dict(bb=(-.08,0,.3),st=(-.22,0,.78),hd=(.36,0,.80),hb=(.40,0,.66),r=(-.52,0,.33),f=(.52,0,.33))
    for a,b in(('bb','st'),('st','hd'),('bb','hb'),('hd','hb'),('bb','r'),('st','r'),('hb','f')): rod(P[a],P[b],.016,m,e)
    rod(P['hd'],(.33,0,.95),.012,g,e);rod((.33,-.24,.98),(.33,.24,.98),.012,k,e);rod(P['st'],(-.25,0,.88),.012,g,e);box((-.38,-.06,.87),(-.12,.06,.92),k,e,.02);box((.42,-.17,.72),(.70,.17,.92),mat('krj','#c99a5b',.8),e,.02);cyl(P['bb'],.09,.02,g,e,'y');return e
def leafy(loc,par=None,h=3.4,r=1.35,seed=1,col='#4e9a3f',n=2600):
    """pohon: batang + ribuan daun"""
    R_=random.Random(seed);e=E('pohon',loc,seed,par);w=mat('batang','#6b4a33',.9);tips=[]
    def br(p,d,l,r0,k):
        q=p+d*l;o=rod(p,q,r0,w,e,8);
        if k==0: tips.append(q);return
        for i in range(3): nd=(d+Vector((R_.uniform(-.8,.8),R_.uniform(-.8,.8),R_.uniform(-.1,.5)))).normalized();br(q,nd,l*.62,r0*.62,k-1)
    br(Vector((0,0,0)),Vector((.05,0,1)).normalized(),h*.42,.085,3)
    v=[];f=[];cs=[]
    for i in range(n):
        c=R_.choice(tips)+Vector([R_.gauss(0,r*.24) for _ in range(3)]);M3=Euler((R_.uniform(-.9,.9),R_.uniform(-.9,.9),R_.uniform(0,6.3))).to_matrix();s=R_.uniform(.09,.17);b=len(v)
        for q in((0,-1,0),(.42,-.2,.12),(0,1,-.1),(-.42,-.2,.12),(0,-.2,0)): v.append(c+M3@(Vector(q)*s))
        f+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4),(b+3,b,b+4)]
    m=mat('daun'+col,col,.45);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.0;obj('daun',v,f,m,e);return e
def banana(loc,par=None,s=1,seed=1):
    R_=random.Random(seed);e=E('pisang',loc,seed,par);e.scale=(s,)*3;m=mat('dpisang','#6cb53d',.38);rod((0,0,0),(0,0,1.3),.09,mat('bpisang','#9aa64e',.7),e)
    for k in range(8):
        a=k*2.4;L=R_.uniform(1.2,1.7);up=R_.uniform(.5,1.1);v=[];n=16
        for i in range(n+1):
            t=i/n;x=L*t*.8;z=1.25+up*t*1.6-1.5*t*t;w=.21*math.sin(min(1,t*1.12+.06)*math.pi)**.55
            for j in(-1,-.5,0,.5,1): v.append((x*math.cos(a)-j*w*math.sin(a),x*math.sin(a)+j*w*math.cos(a),z+abs(j)*.09+.012*math.sin(t*50)*abs(j)))
        obj('d',v,[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n) for j in range(4)],m,e,True)
    return e
def tiles(w,l,m,par=None,loc=(0,0,0),rot=(0,0,0),pit=.21,row=.3):
    """genteng: lebar w (x), panjang l (y, 0=ujung bawah)"""
    nx=int(w/pit*8);ny=int(l/row);v=[];f=[]
    for j in range(ny):
        for t,dz in((0,.035),(.999,.0)):
            for i in range(nx+1): x=i/nx*w;p=(x/pit)%1;v.append((x,(j+t)*l/ny,dz+.045*abs(math.sin(p*math.pi))**.8))
    N=nx+1
    for j in range(ny*2-1):
        for i in range(nx): f.append((j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i))
    o=obj('genteng',v,f,m,par);o.location=loc;o.rotation_euler=rot;s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02;return o
def text(t,size,depth,m,par=None,loc=(0,0,0),rot=(math.pi/2,0,0)):
    c=bpy.data.curves.new(t,'FONT');c.body=t;c.font=bpy.data.fonts.load(R+'/assets/f/gab900.ttf',check_existing=True);c.size=size;c.extrude=depth/2;c.bevel_depth=.008;c.align_x='CENTER';o=link(bpy.data.objects.new(t,c),par);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o
