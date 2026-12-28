import sys;sys.path.insert(0,'/kerja/kos/work');sys.argv=['x']
from film import *
sc.render.resolution_x=1440;sc.render.resolution_y=810
P={'dapur':(0,0),'bersama':(0,1),'101':(0,2),'201':(1,0),'202':(1,1),'203':(1,2),'301':(2,0),'302':(2,1),'303':(2,2)}
out={'pusat':[],'label':{},'kucing':[]}
for f in range(NF):
    a=interp(f);C.data.lens=a[6];look(C,a[:3],a[3:6]);bpy.context.view_layer.update()
    p=wcv(sc,C,Vector((5.75,-.5,4.4)));t=ss(134,150,f);x3=wcv(sc,C,Vector((6.85,0,4.2))).x if f>=150 else .5
    out['pusat'].append([round(p.x*(1-t)+t*(x3 if f>=215 else .5),4),round(1-p.y,4)] if f<215 else [round(.5+(x3-.5)*ss(215,222,f)*0+.0,4),.5])
    if 148<=f<=210: out['label'][f]=[c for k,(r_,c_) in P.items() for q in[wcv(sc,C,Vector((X[c_+1]+1.55,0,Z(r_)+H-SL+.09)))] for c in(round(q.x,4),round(1-q.y,4))]
    if f<=70: q=wcv(sc,C,Vector((6.7,-6.2,.02)));q2=wcv(sc,C,Vector((6.7,-6.2,.42)));out['kucing'].append([round(q.x,4),round(1-q.y,4),round(q2.y-q.y,4)])
json.dump(out,open(R+'/work/titik.json','w'));print('OK',out['pusat'][0],out['pusat'][100],out['kucing'][0],{k:v for k,v in out['label'].items() if k in(156,)})
