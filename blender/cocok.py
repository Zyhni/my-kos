import numpy as np,json,subprocess
from PIL import Image
D='/kerja/my-kos/lampu/';J=json.load(open(D+'data.json'));K=J['skala'];S=(240,135)
def im(k):return (np.asarray(Image.open(D+k+'.webp').convert('RGB').resize((960,540),Image.LANCZOS),float)/255)**2.4*K[k]
P={k:im(k) for k in ['sky','ceil','tumblr','laptop','kota']}
m=np.asarray(Image.open(D+'mask.webp').convert('RGB').resize((960,540)),float)[...,:1]/255
rs=lambda a:a.reshape(135,4,240,4,-1).mean((1,3))
P={k:rs(v) for k,v in P.items()};m=rs(m)
F=rs(np.asarray(Image.open('work/seq/239.png').convert('RGB').resize((960,540),Image.LANCZOS),float)/255)
M=np.array([[.842479062253094,.0423282422610123,.0423756549057051],[.0784335999999992,.878468636469772,.0784336],[.0792237451477643,.0791661274605434,.879142973793104]])
O=np.array([[1.19687900512017,-.0528968517574562,-.0529716355144438],[-.0980208811401368,1.15190312990417,-.0980434501171241],[-.0990297440797205,-.0989611768448433,1.15107367264116]])
def agx(c):
    c=c@M;c=np.clip(np.log2(np.maximum(c,1e-10)),-12.47393,4.026069);c=(c+12.47393)/16.5;x=c*c;y=x*x
    c=15.5*y*x-40.14*y*c+31.96*y-6.868*x*c+.4298*x+.1191*c-.00232
    c=np.clip((np.clip(c,0,1)-.435)*1.12+.435,0,1)**1.05;l=(c@[.2126,.7152,.0722])[...,None];c=l+1.14*(c-l);return np.clip(c@O,0,1)
w=(m<.02)*1.;w[:, :12]=0;w[:, -12:]=0
def f(p):
    c=P['sky']*(1-m)*np.array([.10,.13,.42])+P['ceil']*np.exp(p[3:6])+P['tumblr']*np.exp(p[6])+P['laptop']*np.exp(p[7])+P['kota']*1.25;return agx(c)
R=lambda p:((f(p)-F)*w)[::2,::2].ravel()
class r:x=np.array([-3,-3,-2,0,0,0,0,0.]);
lam=1e-2;e=R(r.x)
for it in range(40):
    Jm=np.stack([(R(r.x+np.eye(8)[i]*1e-3)-e)/1e-3 for i in range(8)],1);A=Jm.T@Jm
    A[:3,:3]+=np.eye(3)
    d=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6),-Jm.T@e);n=np.clip(r.x+d,-9,4);en=R(n)
    if en@en<e@e:r.x,e,lam=n,en,lam*.4
    else:lam*=5
print('amb',np.exp(r.x[:3]).round(4),'ceil',np.exp(r.x[3:6]).round(3),'tum',np.exp(r.x[6:]).round(3),'galat',np.abs((f(r.x)-F)*w).sum()/w.sum()/3)
a=np.concatenate([F,f(r.x)],1);Image.fromarray((a*255).astype('uint8')).resize((1920,540)).save('work/cocok.png')
