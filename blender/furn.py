from lib import *
P=R+'/assets/p2/'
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
    c=bpy.data.curves.new(t,'FONT');c.body=t;c.font=bpy.data.fonts.load(R+'/assets/f/ov800.ttf',check_existing=True);c.size=size;c.extrude=depth/2;c.bevel_depth=.008;c.align_x='CENTER';o=link(bpy.data.objects.new(t,c),par);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o

# ================= versi realistis =================
from lib import _src
_pal=dict(
    kayu=lambda:mat('kayu',rough=.42,tex='oak_veneer_01',scale=.8,bump=.35,sat=.85),kayu2=lambda:mat('kayu2',rough=.45,tex='mocha_oak_veneer',scale=.8,bump=.3),
    putih=lambda:mat('putih',rough=.45,tex='painted_plaster_wall',scale=1.2,tint='#e9e5dc',mix=.35,bump=.12),hitam=lambda:mat('hitam','#0f0f10',.42),besi=lambda:mat('besi','#b9bbbd',.28,metal=1),besih=lambda:mat('besih','#17181a',.42,metal=.5),
    biru=lambda:mat('biru','#143326',.42,coat=.15),pink=lambda:mat('pink','#b8b2a6',.4),kuning=lambda:mat('kuning','#9a7436',.3,metal=1),tomat=lambda:mat('tomat','#7d3524',.5),oranye=lambda:mat('oranye','#b5571f',.4),
    pintu=lambda:mat('pintu',rough=.42,tex='wood_cabinet_worn_long',scale=.55,bump=.5,sat=.9),hijau=lambda:mat('hijau','#2a4a35',.5),
    seprai=lambda:mat('seprai',rough=.92,tex='rough_linen',scale=2.2,tint='#e4e0d8',mix=.5,sheen=.2,bump=.35),plastik=lambda:mat('plastik','#e3e4e4',.35),galon=lambda:mat('galon','#7fb4dc',.1,trans=.85),kaca=lambda:mat('kaca','#ffffff',.02,trans=1))
def M(k): return MATS.get(k) or _pal[k]()
def kain(col): return mat('kain'+col,rough=.95,tex='rough_linen',scale=2.4,tint=col,sheen=.35,bump=.7,mix=.85)
def kaos(col): return mat('kaos'+col,rough=.95,tex='cotton_jersey',scale=5,tint=col,sheen=.2,mix=.8)
def rajut(col): return mat('raj'+col,rough=1,tex='poly_wool_herringbone',scale=2.2,tint=col,sheen=.4,bump=1,mix=.9)
def gordenm(col):
    n='gdn'+col
    if n in MATS: return MATS[n]
    m=mat(n,rough=.95,tex='rough_linen',scale=2.6,tint=col,bump=.4,mix=.7);nt=m.node_tree;b=nt.nodes['Principled BSDF'];o=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0];t=nt.nodes.new('ShaderNodeBsdfTranslucent');x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.38;l=b.inputs['Base Color'].links;nt.links.new(l[0].from_socket,t.inputs[0]);nt.links.new(b.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
_Z=lambda n:np.load(f'{R}/work/{n}.npz')
_SL,_BT=_Z('selimut'),[_Z(f'bantal{i}') for i in range(3)]
_me={}
def meshz(key,v,f,thick=0):
    if key not in _me:
        me=bpy.data.meshes.new(key);me.from_pydata([tuple(map(float,q)) for q in v],[],[tuple(int(i) for i in q) for q in f]);me.shade_smooth();_me[key]=me
    return _me[key]
def pillow(e,c,m,w=.6,d=.4,h=.15,tilt=.0,rz=0,k=None):
    k=k if k is not None else (2 if w<.5 else 0);z=_BT[k];sw=(.68 if k<2 else .46);sd=(.45 if k<2 else .47)
    o=link(bpy.data.objects.new('bantal',meshz(f'btl{k}',z['v'],z['f'])),e);o.data=o.data.copy();o.data.materials.append(m);o.scale=(w/sw,d/sd,h/.16);o.location=(c[0],c[1],c[2]-h/2);o.rotation_euler=(tilt,0,rz);o.modifiers.new('s','SUBSURF').render_levels=1;return o
def bed(loc,rot=0,par=None,col='#4d5a4c',frame='kayu',pil='#8d8a80',blanket=True):
    e=E('kasur',loc,rot,par);k=M(frame);w,l=.54,1.0
    box((-w,-l,.12),(w,l,.24),k,e,.008);box((-w,l-.04,.0),(w,l,.92),k,e,.008);box((-w,-l,0),(w,-l+.035,.30),k,e,.008)
    for x in(-w+.03,w-.03): box((x-.03,-l+.02,0),(x+.03,-l+.08,.2),k,e)
    box((-.5,-.95,.24),(.5,.95,.545),M('seprai'),e,.06,seg=5)
    if blanket:
        v=_SL['v'].copy();v[:,2]=np.maximum(v[:,2],.05);o=link(bpy.data.objects.new('selimut',meshz('slm',v,[q for q in _SL['f'] if min(v[i][1] for i in q)>-.95])),e);o.data=o.data.copy();o.data.materials.append(kain(col));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.022;s.offset=1;o.modifiers.new('b','SUBSURF').render_levels=1
    pillow(e,(-.02,.66,.63),kaos('#eae6de'),.72,.46,.18,.10,.04)
    if pil: pillow(e,(.05,.55,.735),kain(pil),.46,.46,.17,.62,.18)
    return e
def chair(loc,rot=0,par=None,col='kayu'):
    """kursi belajar: menghadap -y"""
    e=E('kursi',loc,rot,par);prop('SchoolChair_01' if col=='biru' else 'painted_wooden_chair_01',(0,0,0),0 if col=='biru' else 0,.88,e);return e
def lamp(loc,rot=0,par=None,col='#ff5a3c',on=0):
    e=E('lampu',loc,rot,par);prop('desk_lamp_arm_01',(0,0,0),math.pi*.5,.62,e,tint=None);return e
def rug(loc,r=.75,cols=('#b9b2a2','#d8d2c4','#8a8475'),par=None,z=.0):
    e=E('karpet',loc,0,par);v=[];f=[];n=96;m=8
    for j in range(m+1):
        for i in range(n): a=i/n*math.tau;q=r*j/m*(1+.006*math.sin(a*7));v.append((q*math.cos(a),q*math.sin(a),.012+.002*math.sin(q*30+a*3) if j<m else .001))
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)];obj('k',v,f,mat('anyam'+cols[0],rough=1,tex='rough_linen',scale=1.1,tint=cols[0],bump=1.4,mix=.9),e,True)
    r_=random.Random(3)
    return e
def rugr(loc,w,d,col,par=None,rot=0): e=E('karpet',loc,rot,par);box((-w/2,-d/2,0),(w/2,d/2,.012),mat('prm'+col,rough=1,tex='dirty_carpet',scale=1.1,tint=col,bump=1,mix=.8),e,.005);return e
def bukus(e,x,w,z,seed=1,y=-.09):
    r=random.Random(seed);x1=x+w;cs=['#2c3a4a','#7b2f25','#c9bfa8','#3d4a38','#e4ddcd','#1f2021','#8b6b3c','#5a6b78','#a89f8d']
    while x<x1:
        t=r.uniform(.014,.04);h=r.uniform(.165,.245);d=r.uniform(.12,.155);c=r.choice(cs);m=mat('bk'+c,rough=.7,tex='rough_linen' if r.random()<.5 else 'cotton_jersey',scale=5,tint=c,bump=.25,mix=.4);o=box((x,y-d/2,z),(x+t*.95,y+d/2,z+h),m,e,.0025);k=mat('kertas','#e7dfcc',.9);box((x+.0015,y-d/2+.002,z+.003),(x+t*.95-.0015,y+d/2-.001,z+h+.0006),k,e,0)
        if r.random()<.55: box((x+.002,y-d/2-.0006,z+h*r.uniform(.6,.8)),(x+t*.95-.002,y-d/2+.001,z+h*.86),mat('lbl'+c,'#d9cfb4' if c not in('#c9bfa8','#e4ddcd') else '#3a3a38',.6),e,0)
        x+=t
def frame(loc,path,w,h,par=None,rot=0,fr='hitam',tape=False):
    e=E('poster',loc,rot,par);m=pic('pc'+path,P+path+'.png',rough=.35);obj('p',[(-w/2,-.012,-h/2),(w/2,-.012,-h/2),(w/2,-.012,h/2),(-w/2,-.012,h/2)],[(0,1,2,3)],m,e,uv=[(0,0),(1,0),(1,1),(0,1)])
    if fr:
        t=.014
        for a,b in(((-w/2-t,-.028,-h/2-t),(w/2+t,0,-h/2)),((-w/2-t,-.028,h/2),(w/2+t,0,h/2+t)),((-w/2-t,-.028,-h/2),(-w/2,0,h/2)),((w/2,-.028,-h/2),(w/2+t,0,h/2))): box(a,b,M(fr),e,.002)
    return e
def mug(loc,par=None,col='#e6e2d8'):
    m=mat('mug'+col,col,.22,coat=.5);e=lathe([(0,.002),(.034,.002),(.038,.01),(.039,.09),(.0355,.09),(.0345,.012),(0,.012)],m,par,loc);bpy.ops.mesh.primitive_torus_add(major_radius=.024,minor_radius=.0045,major_segments=20,minor_segments=8);o=bpy.context.object;o.data.materials.append(m);o.parent=e;o.location=(.042,0,.048);o.rotation_euler=(math.pi/2,0,0);o.data.shade_smooth();return e
def fridge(loc,rot=0,par=None,col='#d9dad8'):
    e=E('kulkas',loc,rot,par);m=mat('klk'+col,col,.28,coat=.4);box((-.28,-.24,.05),(.28,.27,1.45),m,e,.03,seg=4);box((-.28,-.285,.06),(.28,-.245,.965),m,e,.018,seg=4);box((-.28,-.285,.98),(.28,-.245,1.445),m,e,.018,seg=4);box((-.27,-.26,0),(.27,.25,.06),M('hitam'),e)
    for a,b in((.62,.92),(1.03,1.24)): box((-.25,-.315,a),(-.225,-.285,b),M('besi'),e,.008)
    return e
def basket(loc,par=None,col='pink'):
    e=E('ember',loc,0,par);prop('wicker_basket_02',(0,0,0),0,1.35,e,only=0);pillow(e,(.0,0,.27),kaos('#54606a'),.32,.28,.16,.3,.5);pillow(e,(.03,.04,.31),kaos('#e4e0d8'),.24,.22,.12,-.3,.2);return e
def rackc(loc,rot=0,par=None,cols=('#2f3a46','#c9c2b2','#e7e3da','#59614e','#1e2022','#8a6f55')):
    e=E('gantungan',loc,rot,par);k=M('besih')
    for x in(-.42,.42): rod((x,0,.03),(x,0,1.5),.011,k,e);rod((x,-.2,.02),(x,.2,.02),.011,k,e)
    rod((-.42,0,1.48),(.42,0,1.48),.011,k,e);rod((-.42,0,.18),(.42,0,.18),.009,k,e)
    for i,c in enumerate(cols): shirt((-.3+i*.12,0,1.40),c,e,math.pi/2+.12*math.sin(i*3),.95,seed=i)
    return e
FUR=False
MATA=[(-.0245,-.108,.2115),(.0095,-.1185,.2095)];HID=(-.0125,-.1265,.192)
def _warna(nt):
    """warna bulu oranye belang, dada & moncong krem"""
    L=nt.links.new;N=nt.nodes.new;tc=N('ShaderNodeTexCoord');w=N('ShaderNodeTexWave');w.bands_direction='Y';w.inputs['Scale'].default_value=7.5;w.inputs['Distortion'].default_value=5;w.inputs['Detail'].default_value=1.2;w.inputs['Detail Scale'].default_value=7;mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(.45,0,.25);L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],w.inputs['Vector'])
    r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.12;r.color_ramp.elements[0].color=hexc('#a8693a');r.color_ramp.elements[1].position=.5;r.color_ramp.elements[1].color=hexc('#cf9a63');L(w.outputs[1],r.inputs[0]);src=r.outputs[0]
    for c,a,b,col in(((-.005,-.10,.115),.035,.06,'#f0dcbc'),(HID,.012,.021,'#f3e2c8'),((.0,-.10,.0),.045,.065,'#efdcc0'),(HID,.0035,.005,'#b0665a'),(MATA[0],.0036,.0058,'#24150c'),(MATA[1],.0040,.0062,'#24150c')):
        d=N('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=c;L(tc.outputs['Object'],d.inputs[0]);m=N('ShaderNodeMapRange');m.interpolation_type='SMOOTHSTEP';m.inputs[1].default_value=a;m.inputs[2].default_value=b;m.inputs[3].default_value=1;m.inputs[4].default_value=0;L(d.outputs['Value'],m.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';L(m.outputs[0],x.inputs['Factor']);L(src,x.inputs[6]);x.inputs[7].default_value=hexc(col);src=x.outputs[2]
    return src
def cat(loc,rot=0,par=None,s=1.0,fur=None):
    e=prop('concrete_cat_statue',loc,rot,s,par,tint='#c98a4a')
    if 'kulitoyen' not in MATS:
        m=mat('kulitoyen','#8a5426',.85);nt=m.node_tree;nt.links.new(_warna(nt),nt.nodes['Principled BSDF'].inputs['Base Color'])
        m=bpy.data.materials.new('buluoyen');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();h=nt.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='COLOR';h.inputs['Roughness'].default_value=.4;h.inputs['Radial Roughness'].default_value=.6;out=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(h.outputs[0],out.inputs[0]);nt.links.new(_warna(nt),h.inputs['Color']);MATS['buluoyen']=m
    for o in list(e.children):
        o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(MATS['kulitoyen']);o.data.materials.append(MATS['buluoyen'])
        if FUR if fur is None else fur:
            gl=o.vertex_groups.new(name='panjang');gd=o.vertex_groups.new(name='rapat')
            for v in o.data.vertices:
                p=v.co;dm=min((p-Vector(q)).length for q in MATA);dh=(p-Vector(HID)).length;hd=ss(.16,.185,p.z) if p.y<-.02 else 0;wj=1-ss(.015,.05,dh)
                gl.add([v.index],max(.16,1-.3*hd-.35*wj-.45*(1-ss(.007,.022,dm))-(.25 if p.z<.02 else 0)),'REPLACE');gd.add([v.index],0 if dm<.0062 or dh<.0050 else 1,'REPLACE')
            md=o.modifiers.new('bulu','PARTICLE_SYSTEM');ps=md.particle_system;p=ps.settings;p.type='HAIR';p.count=9000;p.hair_length=.0095;p.hair_step=3;p.render_type='PATH';p.child_type='INTERPOLATED';p.rendered_child_count=26;p.child_length=1;p.roughness_1=.0012;p.roughness_2=.0015;p.roughness_endpoint=.0012;p.clump_factor=.25;p.material=2;p.root_radius=.8;p.tip_radius=.1;p.radius_scale=.00042;p.render_step=3;p.length_random=.3
            ps.vertex_group_length='panjang';ps.vertex_group_density='rapat';p.normal_factor=.0055*s;p.object_align_factor=(0,.0022*s,-.0042*s);p.factor_random=.0012*s;p.use_hair_bspline=True
    return e
def sandal(loc,rot,col,par=None):
    col={'#ff5a3c':'#3a2a20','#2443e0':'#1c1d1f','#ffc814':'#6b4a2e','#14205e':'#2b3138'}.get(col,col);e=E('sandal',loc,rot,par);m=mat('sd'+col,col,.75)
    for s in(-1,1):
        v=[];n=24
        for z in(0,.018):
            for i in range(n): a=i/n*math.tau;y=.13*math.sin(a);v.append((s*.055+.043*math.cos(a)*(1+.18*math.sin(a)),y,z))
        obj('s',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,e);rod((s*.055,.075,.018),(s*.055-.038,-.02,.04),.006,M('hitam'),e,6);rod((s*.055,.075,.018),(s*.055+.038,-.02,.04),.006,M('hitam'),e,6)
    return e
_g=None
def tiles(w,l,m,par=None,loc=(0,0,0),rot=(0,0,0),pit=.21,row=.3):
    nx=int(w/pit*10);ny=int(l/row);v=[];f=[];R_=random.Random(int(w*100+l*10));off=[[R_.uniform(-.006,.006) for _ in range(int(w/pit)+2)] for _ in range(ny)]
    for j in range(ny):
        for t,dz in((0,.036),(.999,.0)):
            for i in range(nx+1): x=i/nx*w;p=(x/pit)%1;v.append((x,(j+t)*l/ny+off[j][int(x/pit)]*(1-t),dz+.05*abs(math.sin(p*math.pi))**.75+off[j][int(x/pit)]*.6))
    N=nx+1;f=[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(ny*2-1) for i in range(nx)]
    o=obj('genteng',v,f,m,par);o.location=loc;o.rotation_euler=rot;s=o.modifiers.new('s','SOLIDIFY');s.thickness=.018;return o
def matgenteng(pit=.21,row=.3):
    if 'gentengr' in MATS: return MATS['gentengr']
    m=mat('gentengr',rough=.85,tex='clay_plaster',scale=1.4,tint='#8f4c37',bump=.6,mix=.8);nt=m.node_tree;L=nt.links.new;b,src=_src(m);tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeVectorMath');mp.operation='DIVIDE';mp.inputs[1].default_value=(pit,row,10);fl=nt.nodes.new('ShaderNodeVectorMath');fl.operation='FLOOR';wn=nt.nodes.new('ShaderNodeTexWhiteNoise');L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],fl.inputs[0]);L(fl.outputs[0],wn.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.42,.36,.36,1);e[1].color=(1.25,1.1,1.0,1);x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;L(wn.outputs['Value'],r.inputs[0]);L(src,x.inputs[6]);L(r.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color']);kotor(m,.75,'#2b2a24',1.6,1.6,.42,.7,.1);return m
def pohon(loc,s=1,rot=0,par=None,k='tree_small_02'): return prop(k,loc,rot,s,par)

# ===== Oyen buatan sendiri (oyen.py): kulit + helai bulu + mata + kumis
_OY={}
def _oydata(fur):
    import numpy as np
    if not _OY: _OY['z']=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oyen.npz'))
    z=_OY['z']
    if 'kulitoy' not in MATS:
        m=mat('kulitoy','#b07038',.75);nt=m.node_tree;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='warna';nt.links.new(a.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
        m=bpy.data.materials.new('buluoy');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();h=nt.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='COLOR';h.inputs['Roughness'].default_value=.42;h.inputs['Radial Roughness'].default_value=.55;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='warna';o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(a.outputs[0],h.inputs['Color']);nt.links.new(h.outputs[0],o.inputs[0]);MATS['buluoy']=m
        mat('kumisoy','#f3efe6',.4)
        m=mat('mataoy','#a88a3a',.05,coat=1);nt=m.node_tree;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='warna';nt.links.new(a.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    if 'kulit' not in _OY:
        me=bpy.data.meshes.new('oykulit');v,f=z['v'],z['f'];me.from_pydata(v.tolist(),[],f[:,::-1].tolist() if _putar(v,f) else f.tolist());c=me.color_attributes.new('warna','FLOAT_COLOR','POINT');c.data.foreach_set('color',np.c_[z['cv'],np.ones(len(v))].astype('f').ravel());me.shade_smooth();me.materials.append(MATS['kulitoy']);_OY['kulit']=me
        import math as _m
        n=48;vs=[];cs=[];fs=[]
        for i in range(n//2+1):
            for j in range(n):
                t=_m.pi*i/(n//2);x,y,zz=_m.sin(t)*_m.cos(2*_m.pi*j/n),-_m.cos(t),_m.sin(t)*_m.sin(2*_m.pi*j/n);vs.append((x,y,zz));r=_m.hypot(x,zz)/.80;p=(abs(x)/.27)**1.8+(abs(zz)/.62)**2.2
                if y>0 or r>1.06: k=(.05,.025,.015)
                else:
                    u=.5+.5*_m.sin(_m.atan2(zz,x)*31+3*_m.sin(_m.atan2(zz,x)*7));g=min(1,max(0,(r-.25)/.7));a,b=(.62,.44,.075),(.28,.24,.045);k=[(a[q]*(1-g)+b[q]*g)*(.72+.4*u) for q in range(3)]
                    if r>.93: k=[q*max(.12,1-(r-.93)/.13) for q in k]
                    w=min(1,max(0,(1.12-p)/.22));k=[q*(1-w)+.003*w for q in k]
                cs.append((*k,1))
        for i in range(n//2):
            for j in range(n): fs.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        me=bpy.data.meshes.new('oymata');me.from_pydata(vs,[],fs);c=me.color_attributes.new('warna','FLOAT_COLOR','POINT');c.data.foreach_set('color',np.array(cs,'f').ravel());me.shade_smooth();me.materials.append(MATS['mataoy']);_OY['mata']=me
        K=z['K'];h=bpy.data.hair_curves.new('oykumis');h.add_curves([8]*len(K));h.points.foreach_set('position',K.ravel());h.points.foreach_set('radius',np.tile(np.linspace(.00020,.00005,8),len(K)).astype('f'));h.materials.append(MATS['kumisoy']);_OY['kumis']=h
    if fur and ('bulu%s'%fur) not in _OY:
        P,C=z['P'][::fur],z['C'][::fur];k=fur**.5;h=bpy.data.hair_curves.new('oybulu');h.add_curves([4]*len(P));h.points.foreach_set('position',P.ravel());h.points.foreach_set('radius',np.tile(np.array([.00011,.00011,.00008,.00002])*k,len(P)).astype('f'));a=h.attributes.new('warna','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype('f').ravel());h.materials.append(MATS['buluoy']);_OY['bulu%s'%fur]=h
    return _OY
def _putar(v,f):
    import numpy as np
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];return float(np.einsum('ij,ij->i',a,np.cross(b,c)).sum())<0
def cat(loc,rot=0,par=None,s=1.0,fur=1):
    fur=int(fur or 0);d=_oydata(fur);e=E('oyen',loc,rot,par);e.scale=(s,)*3;z=d['z']
    def ob(n,data,p=(0,0,0),sc_=1,r=(0,0,0)):
        o=bpy.data.objects.new(n,data);bpy.context.scene.collection.objects.link(o);o.parent=e;o.location=p;o.scale=(sc_,)*3;o.rotation_euler=r;return o
    ob('oykulit',d['kulit'])
    for q in z['E']: ob('oymata',d['mata'],q,float(z['ER']),(0,0,float(z['HR'][0])))
    if fur: ob('oykumis',d['kumis'])
    if fur: ob('oybulu',d['bulu%s'%fur])
    return e
