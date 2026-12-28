import sys;sys.path.insert(0,'/kerja/kos/work')
from furn import *
from mathutils.noise import noise
H=2.85;SL=.18;D=3.4;T=.12;X=[0,2.2,5.3,8.4,11.5];Z=lambda f:.12+H*f
st=mat('luar',rough=.85,tex='white_stucco',scale=.45,tint='#efe4da',bump=.8);st2=mat('luar2',rough=.85,tex='white_stucco',scale=.45,tint='#ff9fb8',bump=.7)
con=mat('beton',rough=.85,tex='white_stucco',scale=.5,tint='#b9b2ae');gen=mat('genteng',rough=.8,tex='white_stucco',scale=.8,tint='#cf4f2b',bump=.5)
glass=bpy.data.materials.new('panel');glass.use_nodes=True;nt=glass.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfTransparent');b=nt.nodes.new('ShaderNodeBsdfGlossy');b.inputs['Roughness'].default_value=.04;x=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;nt.links.new(fr.outputs[0],x.inputs[0]);nt.links.new(a.outputs[0],x.inputs[1]);nt.links.new(b.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]);MATS['panel']=glass
B=empty('bangunan');LL=empty('kiri',(0,0,0));RR=empty('kanan',(X[4],0,0))
WALL=dict(a='#ffd9a0',b='#ffc4d3',c='#a9c8ff',d='#ffe27a',e='#f6efe6',f='#ff9d80',g='#b9b6ff')
def wl(c): return mat('dd'+c,rough=.9,tex='white_stucco',scale=.6,tint=c,bump=.4)
def hole(x0,x1,z0,z1,y0,y1,wx0,wx1,wz0,wz1,m,par):
    box((x0,y0,z0),(wx0,y1,z1),m,par,0);box((wx1,y0,z0),(x1,y1,z1),m,par,0);box((wx0,y0,wz1),(wx1,y1,z1),m,par,0)
    if wz0>z0+.01: box((wx0,y0,z0),(wx1,y1,wz0),m,par,0)
def window(x0,x1,z0,z1,y,par,fr='putih',mull=1,cur=None,sill=True):
    m=M(fr);t=.045
    box((x0,y-.05,z0),(x0+t,y+.05,z1),m,par);box((x1-t,y-.05,z0),(x1,y+.05,z1),m,par);box((x0,y-.05,z0),(x1,y+.05,z0+t),m,par);box((x0,y-.05,z1-t),(x1,y+.05,z1),m,par)
    for i in range(1,mull+1): q=x0+(x1-x0)*i/(mull+1);box((q-t/2,y-.03,z0),(q+t/2,y+.03,z1),m,par)
    obj('kc',[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],glass,par)
    if sill: box((x0-.06,y-.14,z0-.05),(x1+.06,y+.06,z0),m,par)
def gorden(x0,x1,z0,z1,y,col,par,gap=.4,seed=0,rod_=True):
    c=(x1-x0)*(1-gap)/2;m=kaos(col)
    for xa in(x0+c/2,x1-c/2): sheet(c,z1-z0,m,par,.028,max(3,int(c/.11)),90,10,(xa,y,z0),seed=seed+xa)
    if rod_: rod((x0-.1,y,z1+.01),(x1+.1,y,z1+.01),.011,M('besih'),par)
LAMPS={};NAMES=['dapur','bersama','101','201','202','203','301','302','303']
fl1=mat('lt1',rough=.35,tex='laminate_floor_02',scale=.45,bump=.4);fl2=mat('lt2',rough=.3,tex='terrazzo_tiles',scale=.5,tint='#e9e2da',mix=.8,bump=.2);fl3=mat('lt3',rough=.25,tex='square_tiled_wall',scale=.55,tint='#fff6ee',bump=.4)
def room(f,c,wall,floor,win=True,curt='#fff4ea',gap=.45):
    n=NAMES[f*3+c];e=empty(n,(X[c+1],0,Z(f)),B);h=H-SL;w=3.1;m=wl(wall)
    box((T/2,-.0,0),(w-T/2,D,.012),floor,e,0)
    for x in(T/2,w-T/2-.01): box((x,0,0),(x+.01,D,h),m,e,0)
    if win: hole(T/2,w-T/2,0,h,D-.02,D+T,1.0,2.3,.95,2.1,m,e);window(1.0,2.3,.95,2.1,D+.05,e);gorden(.88,2.42,.72 if gap<1 else 2.0,2.22,D-.09,curt,e,gap,f+c)
    else: box((T/2,D-.02,0),(w-T/2,D+T,h),m,e,0)
    box((T/2,0,h-.012),(w-T/2,D,h),wl('#fffaf4'),e,0)
    for x in(T/2+.01,w-T/2-.022): box((x,0,0),(x+.012,D-.02,.09),M('putih'),e,.002)
    box((T/2,D-.034,0),(w-T/2,D-.02,.09),M('putih'),e,.002)
    lm=bpy.data.materials.new('bola'+n);lm.use_nodes=True;bb=lm.node_tree.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(1,.95,.88,1);bb.inputs['Emission Color'].default_value=(1,.74,.42,1)
    rod((1.55,1.6,h-.3),(1.55,1.6,h),.006,M('hitam'),e);g=lathe([(.11*math.sin(q*math.pi/14),-.11*math.cos(q*math.pi/14)) for q in range(15)],lm,e,(1.55,1.6,h-.4),n=32);g.visible_shadow=False
    p=point('L'+n,(1.55,1.6,h-.4),0,(1,.70,.40),.11,e);LAMPS[n]=(p.data,bb,1);return e
# ---- lantai 1
r=room(0,0,WALL['d'],fl3,True,'#ff5a3c',.6)   # dapur
box((.1,2.75,0),(2.0,3.36,.86),M('biru'),r,.01);box((.08,2.72,.86),(2.02,3.37,.90),fl2,r,.008)
for x in(.1,.73,1.36): box((x+.015,2.735,.08),(x+.6,2.752,.82),M('biru'),r,.006);cyl((x+.5,2.725,.7),.014,.03,M('kuning'),r,'y')
prop('pot_enamel_01',(.5,3.05,.9),.3,1.1,r);prop('brass_pan_01',(.95,3.05,.9),1.2,.9,r);ricecooker((1.35,3.08,.9),r);prop('wooden_bowl_02',(1.7,2.95,.9),0,1.2,r);fridge((2.7,3.02,0),0,r);galon((2.24,3.1,0),r);prop('small_lpg_tank',(.35,2.45,0),0,.8,r,'#7ed36a')
shelf((.62,3.37,1.45),0,r,.7,0)
for i,c in enumerate(('#ff5a3c','#2443e0','#ffc814')): mug((.42+i*.13,3.27,1.472),r,c)
prop('round_wooden_table_01',(1.45,1.15,0),.4,.72,r)
for a in(.4,2.5,4.4): prop('metal_stool_02',(1.45+.72*math.cos(a),1.15+.72*math.sin(a),0),a,.95,r)
prop('wicker_basket_01',(1.5,1.2,.73),0,.9,r);mug((1.2,1.0,.73),r);frame((3.02,1.6,1.6),'kalender',.42,.56,r,-math.pi/2,None)
r=room(0,1,WALL['f'],fl2,True,'#fff4ea',.55)  # ruang bersama
rugr((1.55,1.55,.012),2.1,1.5,'#2443e0',r);prop('modern_arm_chair_01',(.62,1.9,.02),1.2,.9,r);prop('modern_arm_chair_01',(.72,.85,.02),1.9,.9,r)
box((2.55,.75,0),(3.0,2.25,.42),M('kayu'),r,.01);prop('television_02',(2.76,1.5,.42),-math.pi/2,1.35,r);prop('boombox',(2.78,.98,.42),-math.pi/2,.55,r);prop('potted_plant_02',(2.62,2.85,0),.6,.95,r);prop('football',(1.7,.8,.03),1,1,r,only=1);box((1.2,1.25,.02),(1.9,1.75,.3),M('kayu2'),r,.02);mug((1.4,1.5,.3),r,'#ffc814');prop('gamepad',(1.7,1.45,.3),.5,.42,r)
frame((.07,1.9,1.65),'poster4',.6,.85,r,math.pi/2);bukus(E('b',(2.76,2.05,.42),math.pi/2,r),-.12,.2,0,5,0)
r=room(0,2,WALL['c'],fl1,True,'#ffffff',.5)   # 101 tanaman
bed((.62,2.3,.012),0,r,'#ffc814','kayu','#ff5a3c');desk((2.35,3.02,.012),0,r,1.1,.55);chair((2.3,2.5,.012),math.pi-.3,r,'#ff5a3c');laptop((2.35,3.0,.747),.1,r)
prop('potted_plant_01',(2.62,1.5,.012),0,1.0,r);prop('potted_plant_02',(.45,.75,.012),1,.8,r);prop('potted_plant_04',(1.2,3.32,.95),0,1.1,r);prop('potted_plant_04',(1.5,3.32,.95),2,.9,r);prop('pachira_aquatica_01',(2.6,.6,.012),1,.72,r,only=0) if 0 else None
rug((1.7,1.35,.012),.62,('#3fa564','#f3efe6','#3fa564'),r);prop('watering_can_metal_01',(1.35,.6,.012),.8,1.1,r);shelf((2.2,3.37,1.5) if 0 else (3.03,1.6,1.55),-math.pi/2,r,.9,1,3)
# ---- lantai 2
r=room(1,0,WALL['e'],fl1,True,'#ff9fb8',.45)  # 201 musik
bed((.62,2.3,.012),0,r,'#ff5a3c','putih','#ffc814');prop('Ukulele_01',(2.86,1.2,.35),(-.0,.18,-math.pi/2),1.5,r);box((2.3,2.85,.0),(3.0,3.34,.5),M('kayu2'),r);prop('boombox',(2.65,3.08,.5),0,.75,r);frame((3.03,2.2,1.6),'poster4',.62,.88,r,-math.pi/2);frame((.07,1.5,1.65),'poster1',.5,.72,r,math.pi/2);rug((1.75,1.2,.012),.7,('#ffc814','#ff5a3c','#ffc814'),r);prop('folding_wooden_stool',(2.0,1.35,.03),.5,.95,r);basket((2.7,.55,.012),r,'kuning');fan((1.55,3.0,.012),.3,r,'#ffb3c7',.95)
HERO=room(1,1,WALL['b'],fl1,True,'#fff4ea',.5);r=HERO  # 202
r=room(1,2,WALL['a'],fl2,True,'#2443e0',.55) # 203 buku
bed((2.48,2.3,.012),0,r,'#14205e','kayu','#ffb3c7')
for i in range(4): shelf((.08,1.9,.5+i*.42),math.pi/2,r,1.5,1,20+i)
prop('modern_arm_chair_01',(.75,.75,.012),2.3,.85,r);rugr((1.4,1.2,.012),1.5,1.1,'#ff9d80',r,.1);prop('book_encyclopedia_set_01',(1.55,1.1,.03),.4,.8,r);desk((1.3,3.05,.012),0,r,.9,.5);lamp((1.05,3.1,.747),0,r,'#2443e0');prop('potted_plant_04',(1.6,3.1,.747),0,1,r)
# ---- lantai 3
r=room(2,0,WALL['g'],fl1,True,'#14205e',.35)  # 301 gamer
bed((.62,2.3,.012),0,r,'#14205e','besih','#ff5a3c');desk((2.35,3.0,.012),0,r,1.2,.6,'putih');monitor((2.35,3.08,.747),0,r,4);prop('gamepad',(2.1,2.86,.747),.3,.4,r);chair((2.35,2.4,.012),math.pi+.25,r,'#2443e0');frame((3.03,1.6,1.6),'poster3',.6,.86,r,-math.pi/2);rugr((1.9,1.2,.012),1.4,1.1,'#ff5a3c',r);prop('football',(1.1,.7,.012),0,1,r,only=1);prop('cardboard_box_01',(2.75,.6,.012),.3,.9,r)
G=point('gm',(2.35,2.75,1.35),0,(.35,.3,1),.2,r);LAMPS['301g']=(G.data,None,.35)
r=room(2,1,WALL['e'],fl1,True,'#fff4ea',.6)   # 302 kosong
box((.1,1.35,.012),(1.1,3.3,.16),M('kayu'),r);box((.12,1.37,.16),(1.08,3.28,.36),M('seprai'),r,.05,seg=4);prop('cardboard_box_01',(2.3,2.6,.012),.3,1.1,r);prop('cardboard_box_01',(2.55,2.1,.012),1.3,1.0,r);prop('cardboard_box_01',(2.36,2.55,.38),.9,.85,r);pass
r=room(2,2,WALL['b'],fl2,True,'#ffc814',.5) # 303 rapi
bed((.62,2.3,.012),0,r,'#f3efe6','putih','#ffb3c7');wardrobe((2.55,3.05,.012),0,r,'pink','putih',.85,1.9,.55);rackc((2.72,1.6,.012),math.pi/2,r);frame((.07,1.6,1.6),'poster2',.55,.78,r,math.pi/2);rug((1.65,1.0,.012),.65,('#ffb3c7','#fff4ea','#ffb3c7'),r);prop('potted_plant_02',(.45,.7,.012),2,.75,r)
# ---- 202 kamar utama
r=HERO
bd=bed((.64,2.28,.012),0,r,'#2443e0','kayu','#ffc814');desk((2.0,3.02,.012),0,r,1.25,.55);chair((1.98,2.42,.012),math.pi+.35,r,'#ffc814');laptop((1.95,2.98,.747),.08,r,1.2);DLAMP=lamp((1.52,3.08,.747),math.pi*.0,r,'#ff5a3c',on=0);mug((2.32,2.92,.747),r,'#ff5a3c');prop('potted_plant_04',(2.5,3.1,.747),0,1,r);bukus(E('b',(2.42,2.9,.747),1.2,r),-.05,.06,0,9,0) if 0 else None
wardrobe((2.76,1.75,.012),-math.pi/2,r,'putih','kuning',.95,1.95,.5);prop('Ukulele_01',(2.72,.95,.33),(-.12,.0,-math.pi/2-.3),1.45,r);prop('potted_plant_02',(2.62,.45,.012),1,.8,r)
rug((1.72,1.35,.012),.72,('#ffc814','#fff4ea','#ff5a3c'),r);shelf((.07,2.2,1.52),math.pi/2,r,1.0,1,11);frame((.07,1.15,1.62),'poster3',.5,.72,r,math.pi/2);frame((.62,3.37,1.72),'poster1',.44,.63,r,0,'kayu');prop('wall_clock',(2.68,3.35,1.78),0,1.0,r);fan((1.24,2.95,.012),-.3,r,'#7fb4ff',.0+.95) if 0 else None
OY=cat((1.86,1.12,.03),.25,r,1.05);prop('throw_pillows_01',(1.95,1.1,.03),.4,.7,r) if 0 else None
TL=lights([(.08,.3,2.42),(.08,1.9,2.46),(.08,3.3,2.42),(1.55,3.33,2.48),(3.0,3.33,2.42)],r,emit=0,sag=.09,n=9)
sandal((1.0,.45,.012),.3,'#ff5a3c',r)
# ---- struktur
for f in range(4): box((-.06,0,Z(f)-SL),(X[4]+.06,D+T,Z(f)),con if f<3 else st,B,.01)
for f in range(3):
    for x in X: box((x-T/2,0,Z(f)),(x+T/2,D+T,Z(f)+H-SL),st,B,0)
    box((T/2,D-.02,Z(f)),(X[1]-T/2,D+T,Z(f)+H-SL),st2,B,0)
    # tangga
    if f<2 or 1:
        n=8;h=H/16
        for i in range(n): box((.1,.55+i*.27,Z(f)+h*i),(1.08,.55+(i+1)*.27+.02,Z(f)+h*(i+1)),con,B,.006);box((1.12,.55+(n-i-1)*.27,Z(f)+h*(n+i)),(2.1,.55+(n-i)*.27+.02,Z(f)+h*(n+i+1)),con,B,.006)
        box((.1,.55+n*.27,Z(f)+h*n-.12),(2.1,D-.02,Z(f)+h*n),con,B,.006);rod((1.1,.55,Z(f)+.9),(1.1,.55+n*.27,Z(f)+.9+h*n),.018,M('kuning'),B);rod((1.1,.55+n*.27,Z(f)+.9+h*n),(1.1,.55,Z(f)+.9+h*n*2),.018,M('kuning'),B)
        for i in range(0,n,2): rod((1.1,.7+i*.27,Z(f)+h*(i+1)),(1.1,.7+i*.27,Z(f)+.95+h*i),.009,M('kuning'),B,6)
    p=point(f'tg{f}',(1.1,1.7,Z(f)+2.4),0,(1,.78,.5),.1,B);LAMPS[f'tg{f}']=(p.data,None,.5)
# ---- fasad terbuka
def fas(par,x0,x1,cols,ox):
    for f in range(3):
        z=Z(f);h=H-SL;y0=-T
        for c in cols:
            a,b=X[c]-ox,X[c+1]-ox
            if c==0:   # roster
                box((a-T/2,y0,z),(b,0,z+.3),st2,par,.004);box((a-T/2,y0,z+h-.25),(b,0,z+h),st2,par,.004);box((a-T/2,y0,z+.3),(a+.2,0,z+h-.25),st2,par,.004);box((b-.2,y0,z+.3),(b,0,z+h-.25),st2,par,.004)
                nx,nz=9,11;dx=(b-a-.4)/nx;dz=(h-.55)/nz
                for i in range(1,nx): box((a+.2+i*dx-.018,y0+.01,z+.3),(a+.2+i*dx+.018,-.01,z+h-.25),st,par,0)
                for j in range(1,nz): box((a+.2,y0+.01,z+.3+j*dz-.018),(b-.2,-.01,z+.3+j*dz+.018),st,par,0)
            else:
                n=NAMES[f*3+c-1];col={'201':'tomat','203':'kuning','301':'tomat','101':'biru','202':'biru','302':'kuning','303':'tomat'}.get(n,'kuning')
                box((a,y0,z),(a+.35,0,z+h),st,par,0);hole(a+.35,b,z,z+h,y0,0,a+1.55,b-.3,z+.95,z+2.1,st,par) if 0 else None
                # pintu a+.35..a+1.2, jendela a+1.5..b-.3
                box((a+.35,y0,z+2.08),(a+1.2,0,z+h),st,par,0);box((a+1.2,y0,z),(a+1.5,0,z+h),st,par,0);box((a+1.5,y0,z),(b-.3,0,z+.95),st,par,0);box((a+1.5,y0,z+2.1),(b-.3,0,z+h),st,par,0);box((b-.3,y0,z),(b,0,z+h),st,par,0)
                box((a+.35,-.09,z+.01),(a+1.2,-.04,z+2.07),M(col),par,.006)
                for q in((.12,.95),(1.1,1.95)): box((a+.47,-.1,z+q[0]),(a+1.08,-.088,z+q[1]),M(col),par,.008)
                cyl((a+1.1,-.12,z+1.02),.022,.05,M('besi'),par,'y');box((a+.29,-.13,z),(a+.36,.01,z+2.13),M('putih'),par);box((a+1.19,-.13,z),(a+1.26,.01,z+2.13),M('putih'),par);box((a+.285,-.135,z+2.06),(a+1.265,.012,z+2.135),M('putih'),par)
                window(a+1.5,b-.3,z+.95,z+2.1,-.06,par);gorden(a+1.5,b-.3,z+.98,z+2.08,.07,{'dapur':'#ff5a3c','bersama':'#fff4ea','203':'#2443e0','301':'#14205e','201':'#ff9fb8','303':'#ffc814'}.get(n,'#fff4ea'),par,.42,c+f)
                if n.isdigit(): frame((a+.775,-.105,z+1.62),'n'+n,.21,.14,par,0,None)
                cyl((a+1.35,-.17,z+2.05),.05,.09,M('besih'),par);lm=mat('bk'+n+'l','#ffd9a0',.4,emit=.01);cyl((a+1.35,-.17,z+1.98),.04,.05,lm,par);p=point('k'+n,(a+1.35,-.26,z+1.93),0,(1,.72,.42),.05,par);LAMPS['k'+n]=(p.data,lm.node_tree.nodes['Principled BSDF'],.13)
                r=random.Random(f*7+c)
                if f or c==3: sandal((a+.75,-.42,z+.012),r.uniform(-.4,.4),r.choice(['#ff5a3c','#2443e0','#ffc814','#14205e']),par)
        # selasar
        box((x0-ox-T/2*(ox==0),-1.35,z-SL),(x1-ox+T/2*(ox>0),0,z),con,par,.01);box((x0-ox-T/2*(ox==0),-1.37,z-SL-.02),(x1-ox+T/2*(ox>0),-1.33,z+.03),st2,par,.004)
        if f:
            rod((x0-ox,-1.28,z+.95),(x1-ox,-1.28,z+.95),.022,M('biru'),par);rod((x0-ox,-1.28,z+.12),(x1-ox,-1.28,z+.12),.014,M('biru'),par);k=int((x1-x0)/.13)
            for i in range(k+1): q=x0-ox+(x1-x0)*i/k;rod((q,-1.28,z+.1),(q,-1.28,z+.95),.007,M('biru'),par,6)
        for c in range(len(X)):
            if x0<=X[c]<=x1 and not(ox==0 and X[c]==x1): q=X[c]-ox;box((q-.09,-1.33,z),(q+.09,-1.15,z+h),st,par,.01)
    # atap genteng miring
    w=x1-x0+.12;tiles(w+.3*(1),1.75,gen,par,(x0-ox-(.3 if ox==0 else .0)-.06*(ox==0),-1.62,Z(3)-.18),(.42,0,0));box((x0-ox-T/2,-T,Z(3)-SL),(x1-ox+T/2*(ox>0),0,Z(3)+.55),st,par,.004)
fas(LL,X[0],X[2],[0,1],0);fas(RR,X[2],X[4],[2,3],X[4])
prop('exterior_aircon_unit',(X[3]-X[4]-.55,-.4,Z(2)+2.3-.0),0,.55,RR,only=0);prop('potted_plant_02',(X[1]+2.6,-1.05,Z(1)),0,.62,LL);prop('potted_plant_02',(X[2]-X[4]+2.7,-1.05,Z(2)),1,.62,RR);prop('potted_plant_01',(X[3]-X[4]+2.8,-.55,Z(0)),1,.85,RR);prop('plastic_monobloc_chair_01',(X[3]-X[4]+2.2,-.7,Z(1)),-.5,.85,RR,'#ff5a3c');prop('plastic_monobloc_chair_01',(X[1]+2.3,-.65,Z(0)),.4,.85,LL,'#2443e0');prop('planter_box_01',(X[2]-X[4]+2.2,-1.1,Z(0)),0,1,RR)
def line(p,q,cols,par,s=.85,seed=0):
    rod(p,q,.006,M('hitam'),par,6);p,q=Vector(p),Vector(q);n=len(cols)
    for i,c in enumerate(cols): a=p.lerp(q,(i+.6)/(n+.2));o=shirt(a-Vector((0,0,.09*s)),c,par,math.atan2((q-p).y,(q-p).x)+.08*math.sin(i*2),s,seed=i+seed)
line((X[1]+.2,-1.2,Z(2)+2.15),(X[2]-.2,-1.2,Z(2)+2.15),('#ffc814','#f3efe6','#2443e0','#ff5a3c'),LL)
# ---- atap
P0,P1=X[1]+.1,X[4]
for a,b in(((-.06,D+T-.1,Z(3)),(X[4]+.06,D+T,Z(3)+.55)),((X[4]-.06,0,Z(3)),(X[4]+.06,D+T,Z(3)+.55)),((-.06,0,Z(3)),(.06,D+T,Z(3)+.55))): box(a,b,st,B,.006)
box((.1,.6,Z(3)),(2.2,D,Z(3)+2.15),st2,B,.01);tiles(2.7,1.7,gen,B,(-.2,.25,Z(3)+2.12),(.38,0,0));tiles(2.7,1.7,gen,B,(2.5,D+.25,Z(3)+2.12),(.38,0,math.pi))
box((2.18,1.3,Z(3)+.02),(2.24,2.1,Z(3)+1.95),M('biru'),B)
tk=mat('toren','#ff7a1c',.35)
for x in(9.7,10.9):
    for y in(1.2,2.4): rod((x,y,Z(3)),(x,y,Z(3)+1.1),.035,M('besih'),B)
for y in(1.2,2.4): rod((9.6,y,Z(3)+1.1),(11,y,Z(3)+1.1),.035,M('besih'),B);rod((9.7,y,Z(3)),(10.9,y,Z(3)+1.1),.015,M('besih'),B)
pr=[(0,0),(.68,0),(.72,.04)]
for i in range(7): z=.1+i*.19;pr+=[(.72,z),(.695,z+.03),(.695,z+.06),(.72,z+.09)]
pr+=[(.72,1.45),(.6,1.62),(.25,1.74),(.25,1.8),(0,1.82)];lathe(pr,tk,B,(10.3,1.8,Z(3)+1.13),n=56)
for y in(2.2,2.9):
    for x in(2.6,4.2): rod((x,y,Z(3)),(x,y,Z(3)+1.75),.02,M('besih'),B)
line((2.6,2.2,Z(3)+1.72),(4.2,2.2,Z(3)+1.72),('#ff5a3c','#f3efe6','#2443e0'),B,.95,3);line((2.6,2.9,Z(3)+1.72),(4.2,2.9,Z(3)+1.72),('#f3efe6','#5aa7d6','#ff9d80'),B,.95,8)
sm=mat('huruf','#ffd21f',.35,emit=.01);SIGN=sm.node_tree.nodes['Principled BSDF'];text('MY KOS',1.55,.16,sm,B,(6.55,.35,Z(3)+.75))
for i in range(6): q=4.5+i*.82;rod((q,.45,Z(3)),(q,.45,Z(3)+1.5),.018,M('besih'),B)
rod((4.35,.45,Z(3)+.72),(8.75,.45,Z(3)+.72),.025,M('besih'),B)
# ---- tapak
G0=empty('tapak');GX0,GX1,GY0,GY1=-7.2,18.7,-9.4,6.4
box((GX0,GY0,-.75),(GX1,GY1,-.06),mat('alas','#fffaf5',.5),G0,.14,seg=5);box((GX0+.35,-7.15,-.1),(GX1-.35,GY1-.35,-.0),mat('rumput',rough=.95,tex='grass_ground',scale=.35,tint='#8fbf5a',bump=1,mix=.55),G0,.02);box((GX0+.35,GY0+.35,-.1),(GX1-.35,-7.35,-.03),mat('aspal',rough=.9,tex='asphalt_02',scale=.4,tint='#55565e'),G0,.01);box((GX0+.35,-7.38,-.1),(GX1-.35,-7.12,.05),con,G0,.02)
box((-1.6,-6.9,-.05),(13.1,.2,.02),mat('paving',rough=.85,tex='concrete_pavers',scale=.35,tint='#e6d8cf',bump=.8),G0,.01)
for i in range(9): box((GX0+1+i*2.8,-8.35,-.04),(GX0+2.3+i*2.8,-8.23,-.022),M('putih'),G0,0)
def pagar(x0,x1,y=-6.95):
    box((x0,y-.09,0),(x1,y+.09,.35),st2,G0,.01);k=int((x1-x0)/.14)
    for i in range(k+1): q=x0+(x1-x0)*i/k;rod((q,y,.3),(q,y,1.05),.009,M('biru'),G0,6)
    rod((x0,y,1.05),(x1,y,1.05),.02,M('biru'),G0)
    for x in(x0,x1): box((x-.14,y-.14,0),(x+.14,y+.14,1.3),st,G0,.015);cyl((x,y,1.36),.1,.12,M('kuning'),G0,bev=.03)
pagar(-6.6,3.2);pagar(8.0,18.1)
e=E('plang',(-2.7,-7.02,1.62),0,G0);frame((0,0,0),'papan',2.4,.75,e,0,'putih')
for x in(-.95,.95): rod((x,.03,-1.6),(x,.03,-.3),.025,M('besih'),e)
box((-1.22,0,-.4),(1.22,.05,.4),M('putih'),e);LAMPS['plang']=(point('pl',(-2.7,-7.7,2.2),0,(1,.85,.65),.1,G0).data,None,.35)
prop('street_lamp_01',(16.2,-7.5,0),math.pi,1.05,G0);LAMPS['jalan']=(point('jl',(16.2,-7.2,3.6),0,(1,.75,.45),.12,G0).data,None,2.2)
leafy((-3.6,2.6,0),G0,4.6,1.75,3,'#5aa845',5200);leafy((15.3,3.4,0),G0,5.4,1.9,5,'#6bb150',6500);leafy((-5.6,-3.8,0),G0,2.6,1.0,8,'#7fc04f',3400);banana((13.4,1.6,0),G0,1.5,2);banana((14.0,-1.2,0),G0,1.1,6);banana((-2.2,.8,0),G0,1.25,9)
for i,(x,y) in enumerate(((-3.2,-5.9),(-4.6,-6.1),(9.6,-6.2),(11.6,-6.1),(13.5,-5.8),(16.5,-3),(-5.7,1.2))): prop('fern_02',(x,y,0),i,.55,G0,only=i%4)
bike((10.6,-5.2,.02),.25,G0,'#2443e0');bike((11.3,-4.6,.02),.1,G0,'#ffc814');prop('plastic_crate_02',(12.4,-4.8,.02),.3,1,G0);cat((6.7,-6.2,.02),.5,G0,1.35);prop('garden_hose_wall_mounted_01',(X[4]+.2,1.4,1.1),math.pi/2,1,B)
# ---- siklorama & cahaya
v=[];f=[];n=20
for i in range(n+1):
    t=i/n;y,z=(-60+80*min(1,t*2),-.75) if t<=.5 else (20+30*math.sin((t-.5)*math.pi),-.75+30*(1-math.cos((t-.5)*math.pi)))
    v+=[(-120,y,z),(130,y,z)]
v+=[(-120,50,90),(130,50,90)];f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n+1)]
cym=mat('siklo','#ffc4d3',.95);CYC=obj('siklo',v,f,cym,None,True);obj('samping',[(-95,-90,-1),(-95,60,-1),(-95,60,90),(-95,-90,90)],[(0,1,2,3)],cym);CB=cym.node_tree.nodes['Principled BSDF']
sun=bpy.data.lights.new('sun','SUN');sun.angle=.06;SUN=link(bpy.data.objects.new('sun',sun));SUN.rotation_euler=(math.radians(52),math.radians(8),math.radians(-38))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;BG=wd.node_tree.nodes['Background']
C=cam()
# pemandangan di balik jendela kamar (hanya untuk adegan dalam kamar)
KOTA=empty('kota');r=random.Random(4);kd=mat('kotad','#1c2350',.9);kw=[mat(f'kotaw{i}',c,.5,emit=.01) for i,c in enumerate(('#ffcf87','#ffe9c2','#ffb36b'))];KW=[m.node_tree.nodes['Principled BSDF'] for m in kw]
for i in range(16):
    x=-1+i*.85+r.uniform(-.4,.4);w=r.uniform(1.2,2.4);h=r.uniform(2.2,6.2);y=r.uniform(15,22);box((x,y,-1),(x+w,y+2,h),kd,KOTA,0)
    for a in range(int(w/.42)):
        for b in range(int((h-.5)/.55)):
            if r.random()<.45: q=x+.14+a*.42;t=h-.45-b*.55;obj('jw',[(q,y-.02,t),(q+.2,y-.02,t),(q+.2,y-.02,t+.28),(q,y-.02,t+.28)],[(0,1,2,3)],r.choice(kw),KOTA)
def kota(v):
    for o in KOTA.children: o.hide_render=not v
kota(False)
