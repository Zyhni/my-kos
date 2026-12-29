import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import furn
furn.FUR='FUR' in os.environ
from furn import *
H=2.85;SL=.18;D=3.4;T=.12;X=[0,2.2,5.3,8.4,11.5];Z=lambda f:.12+H*f
st=kotor(mat('luar',rough=.8,tex='painted_plaster_wall',scale=.4,tint='#e6e0d3',mix=.55,bump=.5),.5);bata=kotor(mat('bata',rough=.85,tex='red_brick_03',scale=.62,bump=1,sat=.8),.35,'#2e2620',3)
st2=bata;con=kotor(mat('beton',rough=.85,tex='concrete_wall_004',scale=.5,bump=.6,sat=.4),.4,'#2f2c28',4);gen=matgenteng();ros=kotor(mat('roster',rough=.85,tex='concrete_wall_008' if os.path.exists(R+'/assets/t2/concrete_wall_008_Diffuse.jpg') else 'concrete_wall_004',scale=.7,tint='#cfc7b8',mix=.6),.5)
glass=bpy.data.materials.new('panel');glass.use_nodes=True;nt=glass.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(.9,.94,.92,1);b=nt.nodes.new('ShaderNodeBsdfGlossy');b.inputs['Roughness'].default_value=.015;x=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.5;nt.links.new(fr.outputs[0],x.inputs[0]);nt.links.new(a.outputs[0],x.inputs[1]);nt.links.new(b.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]);MATS['panel']=glass
B=empty('bangunan');LL=empty('kiri',(0,0,0));RR=empty('kanan',(X[4],0,0))
WALL=dict(a='#d8cdb8',b='#dcd6c8',c='#aab5ab',d='#e2dccb',e='#e6e2d9',f='#c4b39a',g='#6f7a80')
def wl(c): return mat('dd'+c,rough=.88,tex='painted_plaster_wall',scale=.55,tint=c,bump=.35,mix=.5)
def hole(x0,x1,z0,z1,y0,y1,wx0,wx1,wz0,wz1,m,par):
    box((x0,y0,z0),(wx0,y1,z1),m,par,0);box((wx1,y0,z0),(x1,y1,z1),m,par,0);box((wx0,y0,wz1),(wx1,y1,z1),m,par,0)
    if wz0>z0+.01: box((wx0,y0,z0),(wx1,y1,wz0),m,par,0)
def window(x0,x1,z0,z1,y,par,fr='pintu',mull=1,cur=None,sill=True):
    m=M(fr);t=.05
    box((x0,y-.05,z0),(x0+t,y+.05,z1),m,par,.003);box((x1-t,y-.05,z0),(x1,y+.05,z1),m,par,.003);box((x0,y-.05,z0),(x1,y+.05,z0+t),m,par,.003);box((x0,y-.05,z1-t),(x1,y+.05,z1),m,par,.003)
    for i in range(1,mull+1): q=x0+(x1-x0)*i/(mull+1);box((q-t/2,y-.035,z0),(q+t/2,y+.035,z1),m,par,.003)
    obj('kc',[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],glass,par)
    if sill: box((x0-.06,y-.12,z0-.05),(x1+.06,y+.06,z0),con,par,.004)
def gorden(x0,x1,z0,z1,y,col,par,gap=.4,seed=0,rod_=True):
    c=(x1-x0)*(1-gap)/2;m=gordenm(col)
    for xa in(x0+c/2,x1-c/2): sheet(c,z1-z0,m,par,.026,max(3,int(c/.1)),110,14,(xa,y,z0),seed=seed+xa*3)
    if rod_:
        rod((x0-.1,y,z1+.01),(x1+.1,y,z1+.01),.011,M('besih'),par)
        for q in(x0-.1,x1+.1): cyl((q,y,z1+.01),.02,.03,M('besih'),par,'x')
LAMPS={};NAMES=['dapur','bersama','101','201','202','203','301','302','303']
fl1=mat('lt1',rough=.32,tex='laminate_floor_03',scale=.5,bump=.3);fl2=mat('lt2',rough=.22,tex='large_floor_tiles_02',scale=.5,bump=.3);fl3=mat('lt3',rough=.25,tex='terrazzo_tiles',scale=.5,bump=.2)
WPOL='#fff'
def room(f,c,wall,floor,win=True,curt='#d9d2c3',gap=.45,acc=None):
    n=NAMES[f*3+c];e=empty(n,(X[c+1],0,Z(f)),B);h=H-SL;w=3.1;m=wl(wall);m2=wl(acc) if acc else m
    box((T/2,-.0,0),(w-T/2,D,.012),floor,e,0)
    for x in(T/2,w-T/2-.01): box((x,0,0),(x+.01,D,h),m,e,0)
    if win: hole(T/2,w-T/2,0,h,D-.02,D+T,1.0,2.3,.95,2.1,m2,e);window(1.0,2.3,.95,2.1,D+.07,e);gorden(.88,2.42,.72 if gap<1 else 2.0,2.22,D-.12,curt,e,gap,f+c)
    else: box((T/2,D-.02,0),(w-T/2,D+T,h),m2,e,0)
    box((T/2,0,h-.012),(w-T/2,D,h),wl('#efece4'),e,0)
    for x in(T/2+.01,w-T/2-.022): box((x,0,0),(x+.012,D-.02,.08),M('putih'),e,.002)
    box((T/2,D-.034,0),(w-T/2,D-.02,.08),M('putih'),e,.002)
    for x in(T/2+.012,): box((x,.5,1.15),(x+.01,.62,1.27),M('plastik'),e,.004)
    # lampu gantung kaca susu
    lm=bpy.data.materials.new('bola'+n);lm.use_nodes=True;bb=lm.node_tree.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(.92,.9,.86,1);bb.inputs['Roughness'].default_value=.25;bb.inputs['Emission Color'].default_value=(1,.76,.48,1)
    rod((1.55,1.6,h-.3),(1.55,1.6,h),.004,M('hitam'),e);cyl((1.55,1.6,h-.02),.05,.03,M('hitam'),e,bev=.006);cyl((1.55,1.6,h-.29),.03,.05,M('kuning'),e,bev=.004);g=lathe([(.11*math.sin(q*math.pi/14),-.11*math.cos(q*math.pi/14)) for q in range(15)],lm,e,(1.55,1.6,h-.4),n=32);g.visible_shadow=False
    p=point('L'+n,(1.55,1.6,h-.4),0,(1,.74,.46),.11,e);LAMPS[n]=(p.data,bb,1);return e
# ---- lantai 1: dapur
r=room(0,0,WALL['d'],fl3,True,'#c9b99c',.6)
box((.1,2.75,0),(2.0,3.36,.86),M('biru'),r,.006);box((.08,2.72,.86),(2.02,3.37,.90),mat('batuhitam',rough=.3,tex='concrete_wall_004',scale=1.2,tint='#4a4a48',bump=.2),r,.004);box((.08,3.36,.90),(2.02,3.375,1.42),mat('keramik',rough=.2,tex='long_white_tiles',scale=1.0,bump=.6),r,0)
for x in(.1,.73,1.36): box((x+.012,2.735,.08),(x+.606,2.752,.835),M('biru'),r,.004);box((x+.2,2.722,.74),(x+.42,2.736,.752),M('kuning'),r,.004)
prop('electric_stove',(2.0,0,0),0,.01,r) if 0 else None
prop('pot_enamel_01',(.5,3.05,.9),.3,1.1,r);prop('brass_pan_01',(.95,3.05,.9),1.2,.9,r);ricecooker((1.35,3.08,.9),r);prop('wooden_bowl_02',(1.7,2.95,.9),0,1.2,r);fridge((2.68,3.02,0),0,r);galon((2.24,3.12,0),r);prop('small_lpg_tank',(.4,2.42,0),0,.8,r)
shelf((.62,3.37,1.6),0,r,.8,0)
for i,c in enumerate(('#8f4a33','#e6e2d8','#3b4a42','#e6e2d8')): mug((.38+i*.13,3.27,1.622),r,c)
prop('round_wooden_table_01',(1.45,1.15,0),.4,.72,r)
for a in(.4,2.5,4.4): prop('metal_stool_02',(1.45+.74*math.cos(a),1.15+.74*math.sin(a),0),a,.95,r)
prop('wicker_basket_01',(1.5,1.2,.73),0,.8,r);mug((1.2,1.0,.73),r);frame((3.02,1.6,1.6),'kalender',.42,.6,r,-math.pi/2,None)
r=room(0,1,WALL['f'],fl2,True,'#e0d8c8',.55,'#8d5f48')  # ruang bersama
rugr((1.55,1.55,.012),2.1,1.5,'#7a6a5a',r);prop('sofa_02',(.62,1.5,.012),math.pi/2,.88,r);prop('modern_wooden_cabinet',(2.82,1.5,.012),-math.pi/2,.8,r);prop('television_02',(2.8,1.75,.55),-math.pi/2,1.35,r);prop('boombox',(2.82,1.05,.55),-math.pi/2,.55,r);prop('potted_plant_02',(2.6,3.0,0),.6,.95,r);prop('coffee_table_round_01',(1.6,1.45,.02),0,.55,r);mug((1.55,1.5,.29),r,'#3b4a42');prop('gamepad',(1.72,1.35,.29),.5,.42,r)
frame((.07,1.5,1.7),'awan',1.0,.73,r,math.pi/2,'kayu2');prop('decorative_book_set_01',(0,0,-9),0,.1,r) if 0 else None;prop('mid_century_lounge_chair',(.8,2.72,.012),.7,.72,r)
r=room(0,2,WALL['c'],fl1,True,'#efeae0',.5)   # 101 tanaman
bed((.64,2.21,.012),0,r,'#8b9583','kayu','#c4b594');desk((2.35,3.0,.012),0,r,1.1,.55);chair((2.3,2.42,.012),math.pi-.3+math.pi,r);laptop((2.35,2.98,.747),.1,r)
prop('potted_plant_01',(2.65,1.4,.012),0,1.15,r);prop('potted_plant_02',(.45,.75,.012),1,.8,r);prop('potted_plant_04',(1.2,3.32,.95),0,1.1,r);prop('potted_plant_04',(1.5,3.32,.95),2,.9,r);prop('potted_plant_02',(2.66,.55,.012),2.2,.7,r)
rug((1.7,1.35,.012),.62,('#cfc7b4',),r);prop('watering_can_metal_01',(1.35,.6,.012),.8,1.1,r);shelf((3.03,1.9,1.55),-math.pi/2,r,.9,1,3);frame((.07,1.6,1.62),'pohon',.5,.68,r,math.pi/2)
# ---- lantai 2
r=room(1,0,WALL['e'],fl1,True,'#c9a78c',.45)  # 201 musik
bed((.64,2.21,.012),0,r,'#7d4a38','kayu2','#d8cdb8');prop('Ukulele_01',(2.98,1.2,1.2),(0,0,-math.pi/2),1.5,r);prop('side_table_01',(2.66,3.02,.012),0,1.0,r);prop('boombox',(2.65,3.05,.56),0,.68,r);frame((3.03,2.2,1.6),'pantai',.62,.86,r,-math.pi/2);frame((.07,1.5,1.65),'gunung',.5,.7,r,math.pi/2);rug((1.75,1.2,.012),.7,('#a89478',),r);prop('folding_wooden_stool',(2.0,1.35,.03),.5,.95,r);basket((2.68,.55,.012),r);fan((1.55,3.0,.012),.3,r,'#d9d9d4',.95)
HERO=room(1,1,WALL['b'],fl1,True,'#e2dccf',.5);r=HERO  # 202
r=room(1,2,WALL['a'],fl2,True,'#4e5d63',.55) # 203 buku
bed((2.46,2.21,.012),0,r,'#34424c','kayu2','#a08d6e')
for i in range(4): shelf((.08,1.9,.5+i*.42),math.pi/2,r,1.5,1,20+i)
prop('mid_century_lounge_chair',(.82,.8,.012),2.5,.78,r);rugr((1.4,1.2,.012),1.5,1.1,'#8a5a44',r,.1);prop('book_encyclopedia_set_01',(1.55,1.1,.03),.4,.6,r);desk((1.3,3.05,.012),0,r,.9,.5,'kayu2');prop('desk_lamp_arm_01',(1.02,3.1,.747),1.2,.6,r);prop('potted_plant_04',(1.6,3.1,.747),0,1,r)
# ---- lantai 3
r=room(2,0,WALL['g'],fl1,True,'#2b3036',.35)  # 301 kerja malam
bed((.64,2.21,.012),0,r,'#2f343a','besih','#6f7a80');desk((2.35,3.0,.012),0,r,1.2,.6,'kayu2');monitor((2.35,3.08,.747),0,r,4);prop('gamepad',(2.1,2.86,.747),.3,.4,r);prop('SchoolChair_01',(2.35,2.4,.012),.25,.86,r);frame((3.03,1.6,1.6),'kota',.86,.62,r,-math.pi/2);rugr((1.9,1.2,.012),1.4,1.1,'#4a4d50',r);prop('football',(1.1,.7,.012),0,1,r,only=1);prop('cardboard_box_01',(2.75,.6,.012),.3,.9,r)
G=point('gm',(2.35,2.75,1.35),0,(.62,.75,1),.2,r);LAMPS['301g']=(G.data,None,.3)
r=room(2,1,WALL['e'],fl1,True,'#e0dacd',.6)   # 302 kosong
box((.1,1.25,.012),(1.1,3.2,.16),M('kayu'),r);box((.12,1.27,.16),(1.08,3.18,.40),M('seprai'),r,.06,seg=5);prop('cardboard_box_01',(2.3,2.6,.012),.3,1.1,r);prop('cardboard_box_01',(2.55,2.1,.012),1.3,1.0,r);prop('cardboard_box_01',(2.36,2.55,.38),.9,.85,r);prop('wooden_broom',(2.9,1.3,.012),(0,-.12,1.5),.95,r)
r=room(2,2,WALL['b'],fl2,True,'#b8a888',.5) # 303 rapi
bed((.64,2.21,.012),0,r,'#e4dfd3','kayu','#a39a86');prop('drawer_cabinet',(2.45,3.08,.012),0,.95,r);rackc((2.72,1.6,.012),math.pi/2,r);frame((.07,1.6,1.6),'beringin',.55,.75,r,math.pi/2);rug((1.65,1.0,.012),.65,('#d6cfbf',),r);prop('potted_plant_02',(.45,.7,.012),2,.75,r)
# ---- 202 kamar utama
r=HERO
bd=bed((.66,2.21,.012),0,r,'#56634f','kayu','#b7a88a');desk((2.0,3.02,.012),0,r,1.25,.55);chair((1.6,2.36,.012),.75,r);laptop((2.02,2.96,.747),-.08,r,1.0);prop('desk_lamp_arm_01',(1.52,3.06,.747),(0,0,2.2),.55,r);mug((2.32,2.92,.747),r,'#8f4a33');prop('potted_plant_04',(2.5,3.1,.747),0,1,r);prop('stationery_supplies',(1.72,2.86,.75),.4,.55,r) if 0 else None
wardrobe((2.76,1.75,.012),-math.pi/2,r,'kayu','kayu',.95,2.0,.5);prop('Ukulele_01',(2.72,.95,.33),(-.12,.0,-math.pi/2-.3),1.45,r);prop('potted_plant_02',(2.62,.45,.012),1,.8,r)
rug((1.72,1.35,.012),.74,('#cbc2ae',),r);shelf((.07,2.2,1.55),math.pi/2,r,1.0,1,11);frame((.07,1.15,1.62),'gunung',.5,.7,r,math.pi/2);frame((.62,3.37,1.72),'pohon',.44,.6,r,0);prop('wall_clock',(2.68,3.35,1.78),0,1.0,r)
OY=cat((1.86,1.12,.03),.25,r,1.15,True)
TL=lights([(.08,.3,2.42),(.08,1.9,2.46),(.08,3.3,2.42),(1.55,3.33,2.48),(3.0,3.33,2.42)],r,emit=0,sag=.09,n=11,r=.008)
sandal((1.0,.45,.012),.3,'#ff5a3c',r)
# ---- struktur
for f in range(4): box((-.06,0,Z(f)-SL),(X[4]+.06,D+T,Z(f)),con if f<3 else st,B,.008)
for f in range(3):
    for x in X: box((x-T/2,0,Z(f)),(x+T/2,D+T,Z(f)+H-SL),st if x in(X[0],X[4]) else con,B,0)
    box((T/2,D-.02,Z(f)),(X[1]-T/2,D+T,Z(f)+H-SL),bata,B,0)
    if 1:
        n=8;h=H/16
        for i in range(n): box((.1,.55+i*.27,Z(f)+h*i),(1.08,.55+(i+1)*.27+.02,Z(f)+h*(i+1)),con,B,.006);box((1.12,.55+(n-i-1)*.27,Z(f)+h*(n+i)),(2.1,.55+(n-i)*.27+.02,Z(f)+h*(n+i+1)),con,B,.006)
        k=M('biru');box((.1,.55+n*.27,Z(f)+h*n-.12),(2.1,D-.02,Z(f)+h*n),con,B,.006);rod((1.1,.55,Z(f)+.9),(1.1,.55+n*.27,Z(f)+.9+h*n),.018,k,B);rod((1.1,.55+n*.27,Z(f)+.9+h*n),(1.1,.55,Z(f)+.9+h*n*2),.018,k,B)
        for i in range(0,n,1): rod((1.1,.7+i*.27,Z(f)+h*(i+1)),(1.1,.7+i*.27,Z(f)+.95+h*i),.008,k,B,6)
    p=point(f'tg{f}',(1.1,1.7,Z(f)+2.4),0,(1,.82,.6),.1,B);LAMPS[f'tg{f}']=(p.data,None,1.1)
# ---- fasad terbuka
def fas(par,x0,x1,cols,ox):
    for f in range(3):
        z=Z(f);h=H-SL;y0=-T
        for c in cols:
            a,b=X[c]-ox,X[c+1]-ox
            if c==0:   # bata + roster
                box((a-T/2,y0-.03,z),(b,0,z+.3),bata,par,0);box((a-T/2,y0-.03,z+h-.25),(b,0,z+h),bata,par,0);box((a-T/2,y0-.03,z+.3),(a+.2,0,z+h-.25),bata,par,0);box((b-.2,y0-.03,z+.3),(b,0,z+h-.25),bata,par,0)
                nx,nz=8,10;dx=(b-a-.4)/nx;dz=(h-.55)/nz
                for i in range(1,nx): box((a+.2+i*dx-.014,y0+.01,z+.3),(a+.2+i*dx+.014,-.01,z+h-.25),ros,par,0)
                for j in range(1,nz): box((a+.2,y0+.01,z+.3+j*dz-.014),(b-.2,-.01,z+.3+j*dz+.014),ros,par,0)
                for i in range(nx):
                    for j in range(nz):
                        q=(a+.2+(i+.5)*dx,-.06,z+.3+(j+.5)*dz)
                        for s in(-1,1): o=box((-.012,-.045,-dx*.62),(.012,.045,dx*.62),ros,par,0);o.location=q;o.rotation_euler=(0,s*math.atan2(dx,dz),0)
            else:
                n=NAMES[f*3+c-1]
                box((a,y0,z),(a+.35,0,z+h),st,par,0)
                box((a+.35,y0,z+2.08),(a+1.2,0,z+h),st,par,0);box((a+1.2,y0,z),(a+1.5,0,z+h),st,par,0);box((a+1.5,y0,z),(b-.3,0,z+.95),st,par,0);box((a+1.5,y0,z+2.1),(b-.3,0,z+h),st,par,0);box((b-.3,y0,z),(b,0,z+h),st,par,0)
                pm=M('pintu');box((a+.35,-.085,z+.01),(a+1.2,-.045,z+2.07),pm,par,.004)
                for q in((.14,.62),(.72,1.2),(1.3,1.95)):
                    for u,v,w_,x_ in((.10,.75,q[0]-.02,q[0]),(.10,.75,q[1],q[1]+.02),(.10,.12,q[0],q[1]),(.73,.75,q[0],q[1])): box((a+.35+u,-.094,z+w_),(a+.35+v,-.084,z+x_),pm,par,.003)
                cyl((a+1.1,-.105,z+1.02),.022,.04,M('kuning'),par,'y');rod((a+1.1,-.125,z+1.02),(a+1.0,-.125,z+1.02),.008,M('kuning'),par);box((a+.29,-.135,z),(a+.355,.01,z+2.13),pm,par,.004);box((a+1.195,-.135,z),(a+1.26,.01,z+2.13),pm,par,.004);box((a+.29,-.137,z+2.065),(a+1.26,.012,z+2.135),pm,par,.004)
                window(a+1.5,b-.3,z+.95,z+2.1,-.06,par);gorden(a+1.5,b-.3,z+.98,z+2.08,.07,{'203':'#4e5d63','301':'#2b3036','201':'#c9a78c','303':'#b8a888','dapur':'#c9b99c'}.get(n,'#e2dccf'),par,.42,c+f)
                for i in range(9): q=a+1.56+i*(b-.3-a-1.62)/8;rod((q,-.15,z+.97),(q,-.15,z+2.08),.006,M('biru'),par,6)
                for q in(1.1,1.95): rod((a+1.5,-.15,z+q),(b-.3,-.15,z+q),.006,M('biru'),par,6)
                if n.isdigit(): frame((a+.775,-.1,z+1.62),'n'+n,.16,.106,par,0,None)
                cyl((a+1.35,-.135,z+2.02),.045,.03,M('hitam'),par,'y');cyl((a+1.35,-.19,z+2.0),.05,.17,M('hitam'),par,bev=.004);lm=mat('bk'+n+'l','#ffe0b0',.4,emit=.01);cyl((a+1.35,-.19,z+1.912),.042,.012,lm,par);p=point('k'+n,(a+1.35,-.24,z+1.86),0,(1,.76,.48),.045,par);LAMPS['k'+n]=(p.data,lm.node_tree.nodes['Principled BSDF'],.13)
                r=random.Random(f*7+c)
                if f or c==3: sandal((a+.75,-.42,z+.012),r.uniform(-.4,.4),r.choice(['#ff5a3c','#2443e0','#ffc814','#14205e']),par);box((a+.5,-.32,z+.0),(a+1.05,-.13,z+.012),rajut('#5a4a3a'),par,.003)
        box((x0-ox-T/2*(ox==0),-1.35,z-SL),(x1-ox+T/2*(ox>0),0,z),con,par,.008)
        box((x0-ox-T/2*(ox==0),-1.33,z-.002),(x1-ox+T/2*(ox>0),-.12,z+.008),mat('lts',rough=.35,tex='brown_floor_tiles',scale=.6,bump=.4,sat=.7),par,0)
        if f:
            k_=M('biru');rod((x0-ox,-1.28,z+1.0),(x1-ox,-1.28,z+1.0),.022,k_,par);rod((x0-ox,-1.28,z+.12),(x1-ox,-1.28,z+.12),.012,k_,par);k=int((x1-x0)/.115)
            for i in range(k+1): q=x0-ox+(x1-x0)*i/k;rod((q,-1.28,z+.1),(q,-1.28,z+1.0),.0065,k_,par,6)
        for c in range(len(X)):
            if x0<=X[c]<=x1 and not(ox==0 and X[c]==x1): q=X[c]-ox;box((q-.09,-1.33,z),(q+.09,-1.15,z+h),st,par,.008)
    w=x1-x0+.12;tiles(w+.3,1.75,gen,par,(x0-ox-(.3 if ox==0 else .0)-.06*(ox==0),-1.62,Z(3)-.18),(.42,0,0));box((x0-ox-T/2,-T,Z(3)-SL),(x1-ox+T/2*(ox>0),0,Z(3)+.55),st,par,.004)
    xa,xb=x0-ox-.36*(ox==0),x1-ox+.3*(ox>0);box((xa,-1.70,Z(3)-.26),(xb,-1.58,Z(3)-.15),M('hitam'),par,.02)   # talang
fas(LL,X[0],X[2],[0,1],0);fas(RR,X[2],X[4],[2,3],X[4])
prop('exterior_aircon_unit',(X[3]-X[4]-.55,-.4,Z(2)+2.18),0,.55,RR,only=0);prop('potted_plant_02',(X[1]+2.6,-1.0,Z(1)),0,.62,LL);prop('potted_plant_02',(X[2]-X[4]+2.7,-1.0,Z(2)),1,.62,RR);prop('potted_plant_01',(X[3]-X[4]+2.8,-.55,Z(0)),1,.95,RR);prop('plastic_monobloc_chair_01',(X[3]-X[4]+2.2,-.7,Z(1)),-.5+math.pi,.85,RR);prop('plastic_monobloc_chair_01',(X[1]+2.3,-.65,Z(0)),.4,.85,LL);prop('planter_box_01',(X[2]-X[4]+2.2,-1.1,Z(0)),0,1,RR);prop('fern_02',(X[2]-X[4]+2.2,-1.1,Z(0)+.35),0,.5,RR,only=0);prop('potted_plant_01',(X[1]+.35,-.95,Z(2)),0,.7,LL);prop('potted_plant_04',(X[1]+2.9,-1.1,Z(2)),0,1.4,LL);prop('plastic_broom',(X[2]-.45,-.2,Z(1)),(.12,0,0),.95,LL);prop('trashbag',(X[1]+.25,-.4,Z(0)),0,.7,LL)
def line(p,q,cols,par,s=.85,seed=0):
    rod(p,q,.0035,M('hitam'),par,6);p,q=Vector(p),Vector(q);n=len(cols)
    for i,c in enumerate(cols): a=p.lerp(q,(i+.6)/(n+.2));shirt(a-Vector((0,0,.09*s)),c,par,math.atan2((q-p).y,(q-p).x)+.08*math.sin(i*2),s,seed=i+seed)
line((X[1]+.2,-1.2,Z(2)+2.15),(X[2]-.2,-1.2,Z(2)+2.15),('#3b4854','#e8e4da','#7d4a38','#59614e'),LL)
# ---- atap
for a,b in(((-.06,D+T-.1,Z(3)),(X[4]+.06,D+T,Z(3)+.55)),((X[4]-.06,0,Z(3)),(X[4]+.06,D+T,Z(3)+.55)),((-.06,0,Z(3)),(.06,D+T,Z(3)+.55))): box(a,b,st,B,.006)
box((.1,.6,Z(3)),(2.2,D,Z(3)+2.15),bata,B,0);tiles(2.7,1.7,gen,B,(-.2,.25,Z(3)+2.12),(.38,0,0));tiles(2.7,1.7,gen,B,(2.5,D+.25,Z(3)+2.12),(.38,0,math.pi))
for x_ in(.1,2.12): obj('gvl',[(x_+q,y,z) for q in(0,.08) for y,z in((.6,Z(3)+2.1),(D,Z(3)+2.1),(2.0,Z(3)+2.78))],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4)],bata,B)
rod((-.3,2.0,Z(3)+2.86),(2.6,2.0,Z(3)+2.86),.09,gen,B,10)
box((-.1,-.16,Z(3)+.5),(X[4]+.1,.14,Z(3)+.62),con,B,.01) if 0 else None
box((2.18,1.3,Z(3)+.02),(2.24,2.1,Z(3)+1.95),M('biru'),B)
tk=kotor(mat('toren','#a9552a',.45),.4,'#3a2a20',3);k_=M('besih')
for x in(9.7,10.9):
    for y in(1.2,2.4): rod((x,y,Z(3)),(x,y,Z(3)+1.1),.035,k_,B)
for y in(1.2,2.4): rod((9.6,y,Z(3)+1.1),(11,y,Z(3)+1.1),.035,k_,B);rod((9.7,y,Z(3)),(10.9,y,Z(3)+1.1),.015,k_,B)
pr=[(0,0),(.68,0),(.72,.04)]
for i in range(7): z=.1+i*.19;pr+=[(.72,z),(.695,z+.03),(.695,z+.06),(.72,z+.09)]
pr+=[(.72,1.45),(.6,1.62),(.25,1.74),(.25,1.8),(0,1.82)];lathe(pr,tk,B,(10.3,1.8,Z(3)+1.13),n=56);rod((10.9,1.8,Z(3)+1.2),(10.9,1.8,Z(3)),.025,M('plastik'),B)
for y in(2.2,2.9):
    for x in(2.6,4.2): rod((x,y,Z(3)),(x,y,Z(3)+1.75),.02,k_,B)
line((2.6,2.2,Z(3)+1.72),(4.2,2.2,Z(3)+1.72),('#7d4a38','#e8e4da','#3b4854'),B,.95,3);line((2.6,2.9,Z(3)+1.72),(4.2,2.9,Z(3)+1.72),('#e8e4da','#8b9583','#b7a88a'),B,.95,8)
sm=mat('huruf','#f1ece0',.35,emit=.01);SIGN=sm.node_tree.nodes['Principled BSDF'];sb=mat('hurufb','#111213',.4,metal=.4)
o=text('MY KOS',1.35,.03,sm,B,(6.55,.262,Z(3)+.82));o2=text('MY KOS',1.35,.15,sb,B,(6.55,.36,Z(3)+.82));
for i in range(6): q=4.5+i*.82;rod((q,.45,Z(3)),(q,.45,Z(3)+1.6),.018,k_,B);rod((q,.45,Z(3)+1.5),(q,1.1,Z(3)),.012,k_,B)
for z in(.8,1.5): rod((4.3,.45,Z(3)+z),(8.8,.45,Z(3)+z),.02,k_,B)
# ---- halaman & jalan
G0=empty('tapak')
rum=mat('rumput',rough=1,tex='aerial_grass_rock',scale=.22,tint='#5c6b3e',mix=.45,bump=1);tanah=mat('tanah',rough=1,tex='grass_path_2',scale=.3,tint='#5f6e3c',mix=.35,bump=1);asp=kotor(mat('aspal',rough=.88,tex='asphalt_02',scale=.3,bump=.8),.35,'#1c1c1c',.6,.6,.4,.75,.12)
def plane(x0,x1,y0,y1,z,m): return obj('pl',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,G0)
plane(-260,260,-13.6,-7.4,-.03,asp);plane(-260,260,-140,-13.9,-.0,rum);plane(-260,260,3.6,420,-.012,rum);plane(-7,18.5,-7.15,6,-.004,tanah);plane(-260,-6.6,-7.15,4,-.006,rum);plane(18.1,260,-7.15,4,-.006,rum)
kj=kotor(mat('kanstin',rough=.9,tex='concrete_wall_004',scale=.6,sat=.4),.5)
for i in range(-40,48): box((i*1.0,-7.42,-.06),(i*1.0+.985,-7.24,.09),kj,G0,.015,seg=1);box((i*1.0,-13.9,-.06),(i*1.0+.985,-13.72,.09),kj,G0,.015,seg=1)
plane(-60,60,-7.25,-6.95,.07,kj)
box((-1.6,-6.95,-.05),(13.1,.0,.02),mat('paving',rough=.85,tex='interlocking_concrete_pavers',scale=.4,bump=1),G0,0);box((3.3,-7.4,-.05),(7.9,-6.9,.025),con,G0,.01)
gr=mat('garis',rough=.9,tex='concrete_floor_worn_001',scale=.8,tint='#c9c5b8',mix=.6)
for i in range(-10,16): box((i*4.2,-10.62,-.04),(i*4.2+2.1,-10.5,-.0265),gr,G0,0)
def pagar(x0,x1,y=-6.95):
    box((x0,y-.09,0),(x1,y+.09,.55),st,G0,.01);box((x0,y-.12,.55),(x1,y+.12,.60),con,G0,.006);k=int((x1-x0)/.12);k_=M('biru')
    for i in range(k+1): q=x0+(x1-x0)*i/k;rod((q,y,.6),(q,y,1.45),.008,k_,G0,6)
    for z in(.7,1.38): rod((x0,y,z),(x1,y,z),.014,k_,G0)
def tiang(x,y=-6.95): box((x-.17,y-.17,0),(x+.17,y+.17,1.65),bata,G0,.0);box((x-.21,y-.21,1.65),(x+.21,y+.21,1.72),con,G0,.012)
pagar(-6.6,3.05);pagar(8.15,18.1)
for x in(-6.6,-2.0+.2,3.2,8.0,13.0,18.1): tiang(x)
for x0,s in((3.2,1),(8.0,-1)): # gerbang geser terbuka
    pass
e=E('plang',(.2,-7.08,1.02),0,G0);box((-.97,-.008,-.32),(.97,.012,.32),M('biru'),e,.004);frame((0,0,0),'papan',1.9,.6,e,0,'hitam');LAMPS['plang']=(point('pl',(.2,-7.45,1.75),0,(1,.85,.65),.08,G0).data,None,.16)
# tiang lampu jalan beton + kabel
def lampujalan(x,y,on='jalan',a=1.6):
    cyl((x,y,3.6),.1,7.2,con,G0,n=20,r2=.07);rod((x,y,6.6),(x,y-a,7.0),.03,k_,G0);box((x-.09,y-a-.35,6.96),(x+.09,y-a+.1,7.04),M('besih'),G0,.02);lm=mat('lpj'+str(x),'#ffe6c0',.4,emit=.01);box((x-.07,y-a-.3,6.945),(x+.07,y-a+.02,6.96),lm,G0,0)
    p=point('jl'+str(x),(x,y-a-.12,6.8),0,(1,.76,.45),.12,G0).data;return p,lm.node_tree.nodes['Principled BSDF']
LJ=[lampujalan(x,-6.6) for x in(-14,16.8,34)];LAMPS['jalan']=(LJ[1][0],LJ[1][1],4.5)
def kabel(p,q,s=.5,r=.012):
    p,q=Vector(p),Vector(q);pts=[p.lerp(q,i/20)-Vector((0,0,s*4*(i/20)*(1-i/20))) for i in range(21)]
    for a,b in zip(pts,pts[1:]): rod(a,b,r,M('hitam'),G0,5)
for z,dy in((6.1,-.12),(6.25,.12),(5.8,0),(5.65,.06)):
    for a,b in((-44,-14),(-14,16.8),(16.8,34),(34,70)): kabel((a,8.6+dy,z+.9),(b,8.6+dy,z+.9),.55+.1*dy)
[cyl((x_,8.6,3.7),.1,7.4,con,G0,n=16,r2=.07) for x_ in(-14,16.8,34)];kabel((16.8,8.6,6.6),(11.4,3.4,Z(3)+.3),.25,.008)
# pohon & semak
pohon((-4.6,1.8,0),1.45,.6,G0);pohon((-6.2,-4.4,0),.95,2.4,G0);pohon((15.6,1.8,0),1.6,1.9,G0);pohon((17.4,-5.4,0),.85,4,G0,'island_tree_02');pohon((-13,6,0),1.7,3,G0);pohon((23,5.5,0),1.8,5,G0);pohon((30,1,0),1.4,2,G0,'island_tree_01');pohon((-22,.5,0),1.4,1,G0,'island_tree_01')
rr=random.Random(5)
for i,(x,y) in enumerate(((-3.2,-5.9),(-4.6,-6.1),(-2.4,-4.4),(9.6,-6.2),(11.6,-6.3),(13.8,-5.8),(14.6,-6.2),(16.5,-3),(-5.7,1.2),(-2.3,-1.2),(13.7,-1.4),(14.1,-3.4),(-3,-2.6))): prop('fern_02',(x,y,0),i,.8,G0,only=i%4)
for i in range(16): prop('calathea_orbifolia_01',(rr.choice([rr.uniform(-6,-2),rr.uniform(13.4,17.6)]),rr.uniform(-6.4,-.5),0),i,.95,G0,only=i%5)
for i in range(10): prop('pachira_aquatica_01',(rr.choice([rr.uniform(-6.2,-2.4),rr.uniform(13.6,17.8)]),rr.uniform(-5.5,2.5),0),i,rr.uniform(.7,1.1),G0,only=i%4)
for i in range(620):
    x=rr.choice([rr.uniform(-7,-1.8),rr.uniform(13.2,18)]);prop('grass_medium_01',(x,rr.uniform(-6.7,5),0),rr.uniform(0,6),rr.uniform(1.1,1.9),G0,only=rr.randrange(17))
for i in range(700): prop('grass_medium_01',(rr.uniform(-24,34),-14.1-abs(rr.gauss(0,3.6)),0),rr.uniform(0,6),rr.uniform(.8,1.5),G0,only=rr.randrange(17))
for i in range(26): prop('weed_plant_02',(rr.uniform(-12,24),-7.12+rr.uniform(-.06,.1),.03),i,1,G0,only=i%5)
bike((9.1,-6.5,.02),.03,G0,'#2c3a4a');bike((8.95,-6.12,.02),-.04,G0,'#7d3524');prop('plastic_crate_02',(2.3,-6.5,.02),.3,1,G0);cat((6.7,-6.2,.02),.5,G0,1.35,True);prop('garden_hose_wall_mounted_01',(X[4]+.2,1.4,1.1),math.pi/2,1,B);prop('covered_car',(-3.6,-8.55,-.03),math.pi/2+.02,1,G0);prop('metal_trash_can',(-1.9,-7.05,.08),0,.8,G0,only=0) if 0 else None
prop('utility_box_01',(19.0,-6.7,.0),0,1,G0)
# tetangga
KOTA=empty('kota');KW=[];_cat=['#d9d2c2','#b9c0b4','#c9a88a','#d4d4d0','#a9b3b8','#c4b28c'];r=random.Random(11)
gd=kotor(mat('gentengjauh',rough=.9,tex='clay_roof_tiles',scale=.45,bump=1),.5);kcg=mat('kacagelap','#10151a',.06,coat=.3);kwn=[mat(f'jendela{i}',c,.5,emit=.01) for i,c in enumerate(('#ffcf8f','#ffe6c0','#ffbe78'))];KW=[m.node_tree.nodes['Principled BSDF'] for m in kwn]
def rumah(x,y,w,d,fl,k,atap=1,rot=0):
    e=E('rumah',(x,y,0),rot,KOTA);h=3.1*fl;m=kotor(mat('tt'+_cat[k%6],rough=.85,tex='painted_plaster_wall',scale=.35,tint=_cat[k%6],mix=.6),.6);box((0,0,0),(w,d,h),m,e,0)
    for f in range(fl):
        n=max(2,int(w/2.4))
        for i in range(n):
            cx=(i+.5)*w/n;z=f*3.1+1.0;kc=r.choice(kwn) if r.random()<.42 else kcg
            for yy,s in((-.02,-1),(d+.02,1)): box((cx-.6,yy-.03,z),(cx+.6,yy+.03,z+1.2),M('hitam') if k%2 else M('putih'),e,0);box((cx-.55,yy-.04,z+.05),(cx-.03,yy+.04,z+1.15),kc,e,0);box((cx+.03,yy-.04,z+.05),(cx+.55,yy+.04,z+1.15),kc,e,0)
        for zz in(f*3.1,): box((-.05,-.05,zz-.08),(w+.05,d+.05,zz+.08),con,e,0) if f else None
    if atap:
        o=.6;t=w*.28;obj('gw',[(0,0,h),(w,0,h),(w/2 if 0 else w,d/2,h+t),(0,d/2,h+t),(0,d,h),(w,d,h)],[(0,3,4),(1,5,2)],m,e);zo=-o*t/(d/2);obj('ar',[(-o,-o,h+zo),(w+o,-o,h+zo),(w+o,d/2,h+t),(-o,d/2,h+t),(-o,d+o,h+zo),(w+o,d+o,h+zo)],[(0,1,2,3),(3,2,5,4)],gd,e);rod((-o,d/2,h+t),(w+o,d/2,h+t),.12,gd,e,8);box((-o,-o-.05,h+zo-.18),(w+o,-o,h+zo+.02),M('kayu2'),e,0);box((-o,d+o,h+zo-.18),(w+o,d+o+.05,h+zo+.02),M('kayu2'),e,0)
    else:
        for a_,b_ in(((0,0,h),(w,.12,h+.8)),((0,d-.12,h),(w,d,h+.8)),((0,0,h),(.12,d,h+.8)),((w-.12,0,h),(w,d,h+.8))): box(a_,b_,m,e,0)
        lathe([(0,0),(.6,0),(.6,1.3),(.3,1.5),(0,1.5)],tk if k%2 else M('biru'),e,(w*.7,d*.5,h+1.0),n=24);rod((w*.7,d*.5,h),(w*.7,d*.5,h+1),.3,con,e,8)
rumah(-17.5,-1.5,8,8,2,0,1);rumah(21,-1.8,8.5,8,2,2,0);rumah(-28,-2,9,8,1,3,1);rumah(31,-1,9,8,2,4,1);rumah(41.5,-2,9,8,1,1,1);rumah(-39,-1,9,8,2,5,0)
for j,y in enumerate((11,23,36,50,66,84)):
    x=-52-j*22+r.uniform(0,5)
    while x<66+j*22: w=r.uniform(7,11);rumah(x,y+r.uniform(-1,1.5),w,r.uniform(7,9),r.choice([1,1,2,2,3] if j else [1,1,2]),r.randrange(6),r.random()<.75);x+=w+r.uniform(1.2,4)
for i in range(60): y=r.choice([20,33,46,61,78,96])+r.uniform(-1,1);prop(r.choice(['tree_small_02','island_tree_01','island_tree_02']),(r.uniform(-60-y,70+y),y,0),r.uniform(0,6),r.uniform(1.2,2.3),KOTA)
for i in range(40): y=r.uniform(118,150);prop(r.choice(['tree_small_02','island_tree_01']),(r.uniform(-190,190),y,0),r.uniform(0,6),r.uniform(2.6,4.4),KOTA)
for x,y,w,d,fl,k,a in((-34,-26,10,8,2,1,1),(-47,-27,10,8,1,0,1),(-60,-26,10,9,2,3,0),(-74,-27,11,9,1,5,1),(-90,-28,12,9,2,2,1),(-54,-1,10,8,1,4,1),(-68,-2,11,8,2,0,1),(-84,-1,12,8,1,2,1),(55,-1,10,8,2,3,1),(70,-2,11,8,1,5,1),(40,-27,10,8,2,2,1),(54,-26,10,8,1,4,1)): rumah(x,y,w,d,fl,k,a)
for i in range(34): prop(r.choice(['tree_small_02','island_tree_01','island_tree_02']),(-r.uniform(24,110),r.choice([r.uniform(-20,-16),r.uniform(-60,-38),r.uniform(-75,-45)]),0),r.uniform(0,6),r.uniform(1.0,2.4),KOTA)
for i in range(30): prop(r.choice(['tree_small_02','island_tree_01']),(-r.uniform(125,190),r.uniform(-90,110),0),r.uniform(0,6),r.uniform(2.6,4.4),KOTA)
def kota(v): pass
# ---- langit: tiga foto langit yang dicampur menurut jam
sun=bpy.data.lights.new('sun','SUN');sun.angle=.02;SUN=link(bpy.data.objects.new('sun',sun))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;nt=wd.node_tree;L=nt.links.new;BG=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');SKY={}
def lang(n,az,clamp,sat=1):
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(az));L(tc.outputs['Generated'],mp.inputs[0]);t=nt.nodes.new('ShaderNodeTexEnvironment');t.image=bpy.data.images.load(f'{R}/assets/h/{n}.hdr');L(mp.outputs[0],t.inputs[0]);mn=nt.nodes.new('ShaderNodeVectorMath');mn.operation='MINIMUM';mn.inputs[1].default_value=(clamp,)*3;L(t.outputs[0],mn.inputs[0]);s=nt.nodes.new('ShaderNodeVectorMath');s.operation='SCALE';s.inputs[3].default_value=0;L(mn.outputs[0],s.inputs[0]);SKY[n]=s.inputs[3];return s.outputs[0],mp
a,MP1=lang('kloofendal_48d_partly_cloudy_puresky',150,6);b,MP2=lang('qwantani_dusk_2_puresky',-60,4);c,MP3=lang('qwantani_night_puresky',90,1)
p1=nt.nodes.new('ShaderNodeVectorMath');p2=nt.nodes.new('ShaderNodeVectorMath');L(a,p1.inputs[0]);L(b,p1.inputs[1]);L(p1.outputs[0],p2.inputs[0]);L(c,p2.inputs[1]);TN=nt.nodes.new('ShaderNodeVectorMath');TN.operation='MULTIPLY';TN.inputs[1].default_value=(1,1,1);L(p2.outputs[0],TN.inputs[0]);L(TN.outputs[0],BG.inputs[0]);BG.inputs[1].default_value=1
C=cam()

import json
wd.name='langit'
for k,v in dict(BG=BG,TN=TN,**{'S_'+n:v.node for n,v in SKY.items()}).items(): v.name=k
def nm(b): return next(m.name for m in bpy.data.materials if m.node_tree and any(n==b.id_data.nodes.get('Principled BSDF') for n in m.node_tree.nodes) and m.node_tree==b.id_data) if b else None
def nn(b): return next(m.name for m in bpy.data.materials if m.node_tree==b.id_data) if b else None
json.dump(dict(L={k:[l.name,nn(b),g] for k,(l,b,g) in LAMPS.items()},LJ=[[l.name,nn(b)] for l,b in LJ],KW=[nn(b) for b in KW],SIGN=nn(SIGN),sky=list(SKY),o=dict(LL=LL.name,RR=RR.name,SUN=SUN.name,C=C.name,HERO=HERO.name,OY=OY.name,B=B.name,G0=G0.name,KOTA=KOTA.name,TL=getattr(TL,'name',None))),open(R+'/work/scene.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=R+'/work/scene.blend',compress=False)
