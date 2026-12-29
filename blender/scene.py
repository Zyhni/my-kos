import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import lib,furn
from furn import *
bpy.ops.wm.open_mainfile(filepath=_R+'/work/scene.blend')
sc=lib.sc=furn.sc=bpy.context.scene
furn._me.clear();MATS.clear();MATS.update({m.name:m for m in bpy.data.materials})
_j=json.load(open(_R+'/work/scene.json'));_p=lambda n:bpy.data.materials[n].node_tree.nodes['Principled BSDF'] if n else None
LAMPS={k:(bpy.data.lights[a],_p(b),g) for k,(a,b,g) in _j['L'].items()};LJ=[(bpy.data.lights[a],_p(b)) for a,b in _j['LJ']];KW=[_p(n) for n in _j['KW']];SIGN=_p(_j['SIGN'])
_n=sc.world.node_tree.nodes;BG=_n['BG'];TN=_n['TN'];SKY={k:_n['S_'+k].inputs[3] for k in _j['sky']}
for _k,_v in _j['o'].items(): globals()[_k]=bpy.data.objects.get(_v) if _v else None
sun=SUN.data
H=2.85;SL=.18;D=3.4;T=.12;X=[0,2.2,5.3,8.4,11.5];Z=lambda f:.12+H*f
def kota(v): pass
NAMES=['dapur','bersama','101','201','202','203','301','302','303']
for _o in sc.objects:
    if _o.type=='MESH' and _o.parent and abs(_o.parent.location.x+3.6)<.01 and abs(_o.parent.location.y+8.55)<.01: _o.hide_render=True;print('sembunyi',_o.name)
_n=0
for _e in KOTA.children:
    if _e.name.startswith('rumah') and -9<_e.location.x<17 and 5<_e.location.y<60:
        _h=max((_o.location.z+max(c[2] for c in _o.bound_box)) for _o in _e.children if _o.type=='MESH')
        if _h>5.75:
            _n+=1
            for _o in _e.children_recursive: _o.hide_render=True
print('sembunyi rumah',_n)
_d=bpy.data.objects['dapur'];_k=E('kompor',(.55,3.03,.9),0,_d)
_b=mat('bajakompor','#c9cbcc',.25,metal=1);box((-.33,-.18,.012),(.33,.18,.075),_b,_k,.008)
for _x in(-.16,.16):
    cyl((_x,.02,.08),.075,.012,M('hitam'),_k,n=28);cyl((_x,.02,.09),.035,.014,M('kuning'),_k,n=20);cyl((_x,-.19,.045),.02,.022,M('hitam'),_k,'y',n=18)
    for _i in range(4): _a=_i*math.pi/2+.78;box((-.05,-.004,.09),(.05,.004,.105),M('hitam'),_k,0).matrix_basis=Matrix.Translation((_x+.055*math.cos(_a),.02+.055*math.sin(_a),0))@Matrix.Rotation(_a,4,'Z')
for _o in _d.children:
    if (_o.location-Vector((.5,3.05,.9))).length<.01: _o.location=(.39,3.05,1.005)
    elif (_o.location-Vector((.95,3.05,.9))).length<.01: _o.location=(.72,3.06,1.005);_o.scale*=.9
# ganti kucing lama dengan Oyen yang baru
for _e in [o for o in sc.objects if o.type=='EMPTY' and any(c.type=='MESH' and any(m and m.name.startswith('kulitoyen') for m in c.data.materials) for c in o.children)]:
    _l=_e.matrix_world.translation.copy()
    for _c in list(_e.children): bpy.data.objects.remove(_c)
    cat((0,0,0),0,_e,1.0,3 if _e.scale[0]>1.3 else 1);print('Oyen',[round(v,2) for v in _l],_e.name,_e==OY)
