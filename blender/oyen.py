# Oyen: bentuk dari gabungan SDF -> marching cubes, warna belang & helai bulu dihitung per titik. Hasil: oyen.npz
import numpy as np,time
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates,gaussian_filter
V=lambda *a:np.array(a,np.float32)
rng=np.random.default_rng(4)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell(p,c,r):
    r=V(*r);q=(p-V(*c));k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-9)
def cone(p,a,b,ra,rb):
    a,b=V(*a),V(*b);ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
def rotz(p,c,a,b=0):
    # putar titik ke ruang kepala
    q=p-V(*c);ca,sa=np.cos(-a),np.sin(-a);x=q[...,0]*ca-q[...,1]*sa;y=q[...,0]*sa+q[...,1]*ca;z=q[...,2];cb,sb=np.cos(-b),np.sin(-b)
    return np.stack([x*cb+z*sb,y,-x*sb+z*cb],-1)+V(*c)
HC=(0,-.034,.214);HR=(.30,.07)      # poros kepala, menoleh & miring
MX=.0162;EYE=[(s*MX,-.0648,.2258) for s in(-1,1)];ER=.0098;NOSE=(0,-.0905,.2146)
def ear(p,s,inner=0):
    a=V(s*.0225,-.040,.2375);b=V(s*.0350,-.0390,.2775);ax=b-a;L=np.linalg.norm(ax);ax/=L;f=V(s*.45,-1,.05);f-=ax*(f@ax);f/=np.linalg.norm(f);w=np.cross(ax,f);q=p-a;t=q@ax/L;u=q@w;d=q@f
    tt=np.clip(t,0,1);hw=.0182*(1-tt)**.66*(1+.25*tt)+.0012;th=.0085*(1-tt)**.8+.0016
    if inner: hw=hw*.80;d=d-.0062*(1-tt*.6);th=th*.95
    g=(np.sqrt((u/hw)**2+(d/th)**2)-1)*np.minimum(hw,th);return np.maximum(g,np.maximum(-t-.25,t-1)*L)
def kepala(p):
    d=ell(p,(0,-.036,.2245),(.0370,.0360,.0305))
    for s in(-1,1): d=smin(d,ell(p,(s*.0185,-.050,.2115),(.0185,.0190,.0165)),.012)
    d=smin(d,cone(p,(0,-.060,.2325),(0,-.0825,.2175),.0125,.0068),.010)
    m=np.minimum(ell(p,(-.0072,-.0800,.2090),(.0098,.0110,.0078)),ell(p,(.0072,-.0800,.2090),(.0098,.0110,.0078)));d=smin(d,m,.006)
    d=smin(d,ell(p,(0,-.0775,.2010),(.0085,.0090,.0062)),.0045)
    for s in(-1,1):
        d=smin(d,ear(p,s),.007);d=np.maximum(d,-ear(p,s,1)-.0002)
        # kelopak: cekungan mata lonjong miring
        e=EYE[0 if s<0 else 1];q=p-V(*e);c,z=np.cos(s*.22),np.sin(s*.22);x=q[...,0]*c+q[...,2]*z;zz=-q[...,0]*z+q[...,2]*c;o=ell(np.stack([x,q[...,1],zz],-1),(0,-.012,0),(.0092,.0150,.0074));d=-smin(-d,o,.0022)
    for s in(-1,1): # kelopak atas & bawah
        e=EYE[0 if s<0 else 1];q=p-V(*e);c,z=np.cos(s*.16),np.sin(s*.16);xx=q[...,0]*c+q[...,2]*z;zz=-q[...,0]*z+q[...,2]*c;b=np.linalg.norm(q,axis=-1)-(ER+.0011);lid=np.minimum(np.maximum(b,.0070-42*xx*xx-zz),np.maximum(b,zz+.0064-34*xx*xx));d=smin(d,lid,.0016)
    d=smin(d,ell(p,NOSE,(.0046,.0030,.0033)),.0012)
    return d
TAIL=np.array([(0,.088,.022),(.030,.099,.015),(.062,.088,.012),(.083,.052,.0115),(.086,.010,.0112),(.074,-.030,.0110),(.048,-.060,.0105),(.020,-.083,.0100)],np.float32)
def tailpts(n=60):
    t=np.linspace(0,len(TAIL)-1,n);o=[]
    for u in t:
        i=min(int(u),len(TAIL)-2);f=u-i;P=[TAIL[max(0,min(len(TAIL)-1,i+j))] for j in(-1,0,1,2)];o.append(.5*(2*P[1]+(P[2]-P[0])*f+(2*P[0]-5*P[1]+4*P[2]-P[3])*f*f+(-P[0]+3*P[1]-3*P[2]+P[3])*f**3))
    return np.array(o,np.float32)
TP=tailpts()
def badan(p):
    d=smin(cone(p,(0,-.030,.203),(0,-.020,.160),.0285,.0345),cone(p,(0,-.018,.155),(0,.030,.082),.0365,.0480),.016)
    d=smin(d,ell(p,(0,.042,.054),(.0530,.0500,.0540)),.020);d=smin(d,ell(p,(0,-.036,.142),(.0260,.0230,.0380)),.014)
    for s in(-1,1):
        l=cone(p,(s*.0200,-.036,.128),(s*.0170,-.052,.018),.0180,.0108);l=smin(l,ell(p,(s*.0172,-.0625,.0108),(.0132,.0175,.0108)),.008)
        for i in range(4): l=smin(l,ell(p,(s*.0172+(i-1.5)*.0062,-.0745+abs(i-1.5)*.0022,.0072),(.0036,.0052,.0062)),.0022)
        d=smin(d,l,.009)
        h=ell(p,(s*.0440,.026,.050),(.0220,.0440,.0460));h=smin(h,cone(p,(s*.0500,.020,.013),(s*.0480,-.030,.0095),.0130,.0098),.012)
        for i in range(4): h=smin(h,ell(p,(s*.0480+(i-1.5)*.0055,-.0400+abs(i-1.5)*.002,.0068),(.0032,.0046,.0056)),.0022)
        d=smin(d,h,.012)
    return d
def ekor(p):
    d=np.full(p.shape[:-1],9.,np.float32)
    for i in range(0,len(TP)-1,2):
        a,b=TP[i],TP[min(i+2,len(TP)-1)];r=lambda j:.0112-.0022*(j/len(TP));d=np.minimum(d,cone(p,a,b,r(i),r(i+2)))
    return d
def sdf(p):
    return smin(smin(badan(p),kepala(rotz(p,HC,*HR)),.012),ekor(p),.005)
t0=time.time();h=.00115;lo=V(-.085,-.112,-.004);hi=V(.106,.120,.296);n=((hi-lo)/h).astype(int);ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
F=np.empty(n,np.float32)
for k in range(0,n[2],32):
    g=np.stack(np.meshgrid(ax[0],ax[1],ax[2][k:k+32],indexing='ij'),-1).astype(np.float32);F[...,k:k+32]=sdf(g)
v,f,_,_=marching_cubes(F,0,spacing=(h,)*3);v=(v+lo).astype(np.float32);print('mesh',len(v),len(f),round(time.time()-t0,1))
G=np.stack(np.gradient(gaussian_filter(F,.8),h),-1)
def grad(p):
    q=((p-lo)/h).T;o=np.stack([map_coordinates(G[...,i],q,order=1,mode='nearest') for i in range(3)],-1);return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-6)
# ---- warna
def noise(p,s,seed):
    r=np.random.default_rng(seed).random((24,24,24)).astype(np.float32);return map_coordinates(r,((p*s)%23).T,order=1,mode='wrap')*2-1
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
lin=lambda c:np.array([(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)],np.float32)
def warna(p):
    q=rotz(p,HC,*HR);x,y,z=p.T;hx,hy,hz=q.T;kep=ss(.196,.208,hz)*(hy<.02);n1=noise(p,55,1);n2=noise(p,170,2);n3=noise(p,600,3)
    dt=np.min(np.linalg.norm(p[:,None]-TP[None,::3],axis=2),1);it=np.argmin(np.linalg.norm(p[:,None]-TP[None],axis=2),1);ek=1-ss(.0125,.016,dt)
    base=lin('#c47a36')*(1+.10*n1[:,None]);gelap=lin('#7e3d14');krem=lin('#e3b67e');putih=lin('#f4ede2')
    # belang badan: melintang tulang punggung
    sud=np.arctan2(z-.03,y+.10);s=np.sin(sud*21+n1*1.5+np.abs(x)*22);bl=ss(.25,.8,s+.25*n2)*ss(.0,.03,z-.012)
    garis=ss(.010,.004,np.abs(x+.003*n1))*(y>.0)*ss(.10,.14,z+y);bl=np.maximum(bl,garis*.8)
    kaki=(y<-.02)&(z<.115);bl=np.where(kaki,ss(.35,.85,np.sin(z*330+n1*1.2)+.2*n2)*.85,bl)
    # kepala: huruf M di dahi, garis pipi
    m=ss(.35,.85,np.cos(hx*430+n1*.8)+.15*n2)*ss(.234,.242,hz)*ss(-.028,-.05,hy);pip=ss(.45,.9,np.sin((hz-.55*np.abs(hx))*620+n1))*ss(.021,.027,np.abs(hx))*ss(.202,.208,hz)*ss(.236,.228,hz)
    blk=np.maximum(m,pip);bl=bl*(1-kep)+blk*kep;rg=ss(.2,.8,np.sin(it*.62+n1));bl=bl*(1-ek)+rg*ek
    c=base*(1-bl[:,None]*.88)+gelap*bl[:,None]*.88
    def mix(c,k,w): w=np.clip(w,0,1)[:,None];return c*(1-w)+k*w
    c=mix(c,krem,.55*(1-ek)*(1-kep)*ss(.03,.0,z)) ;c=mix(c,krem,.75*kep*np.exp(-(((np.abs(hx)-.013)/.012)**2+((hz-.2135)/.007)**2)))
    d=np.minimum(np.linalg.norm((p-V(0,-.052,.158))/V(.024,.03,.045),axis=1),np.linalg.norm((p-V(0,-.05,.115))/V(.020,.03,.04),axis=1));c=mix(c,putih,ss(1.15,.75,d+.22*n1)*(1-kep*.3))
    c=mix(c,putih,ss(.030,.020,z+.004*n1)*(y<-.03)*(1-ek)*(np.abs(x)<.066))
    mz=np.minimum(np.linalg.norm((q-V(0,-.084,.2070))/V(.0165,.017,.0085),axis=1),np.linalg.norm((q-V(0,-.078,.199))/V(.013,.016,.009),axis=1));c=mix(c,putih,ss(1.12,.85,mz+.08*n1))
    c=mix(c,putih,.6*kep*ss(.0055,.002,np.abs(hx))*ss(.226,.218,hz)*ss(-.07,-.078,hy))
    c=c*(1+.12*n3[:,None]);halus=np.zeros(len(p),bool)
    # telinga dalam, tepi mata, hidung, mulut
    for s in(-1,1):
        di=ear(q,s,1);w=ss(.0012,.0002,di)*(hz>.2445);c=mix(c,lin('#d8a893'),w*.8)
        e=V(*EYE[0 if s<0 else 1]);r=np.linalg.norm(q-e,axis=1);a_=s*.16;xx=(hx-e[0])*np.cos(a_)+(hz-e[2])*np.sin(a_);zz=-(hx-e[0])*np.sin(a_)+(hz-e[2])*np.cos(a_);bk=np.minimum(.0070-42*xx*xx-zz,zz+.0064-34*xx*xx);w=ss(.0128,.0112,r)*(hy<-.058)*ss(-.0016,-.0004,bk);c=mix(c,krem,.6*ss(.0165,.0125,r)*(hy<-.055));c=mix(c,lin('#3a2015'),w);halus|=(w>.35)
    w=ss(1.35,1.1,np.linalg.norm((q-V(*NOSE))/V(.0046,.0034,.0033),axis=1));c=mix(c,lin('#b9685c'),w);halus|=(w>.3)
    mt=((np.abs(hx)<.0006)&(hz<.2125)&(hz>.2050))|((np.abs(hz-(.2050-.9*np.maximum(0,.004-np.abs(np.abs(hx)-.005))*.0+(np.abs(hx)-.004)**2*18))<.0006)&(np.abs(hx)<.0125));mt&=hy<-.075;c=mix(c,lin('#54291f'),mt*.85)
    return np.clip(c,0,1).astype(np.float32),halus
cv,hv=warna(v)
# ---- bulu
def kedunia(q):
    c=V(*HC);a,b=HR;q=q-c;cb,sb=np.cos(b),np.sin(b);x=q[:,0]*cb+q[:,2]*sb;z=-q[:,0]*sb+q[:,2]*cb;ca,sa=np.cos(a),np.sin(a);return np.stack([x*ca-q[:,1]*sa,x*sa+q[:,1]*ca,z],1)+c
def helai(N,seed):
    r=np.random.default_rng(seed);a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];A=np.linalg.norm(np.cross(b-a,c-a),axis=1);cen=(a+b+c)/3;hd=ss(.198,.21,cen[:,2]);w=A*(1+1.6*hd);i=r.choice(len(f),N,p=w/w.sum());u,vv=r.random((2,N));k=u+vv>1;u[k]=1-u[k];vv[k]=1-vv[k];p=a[i]+(b-a)[i]*u[:,None]+(c-a)[i]*vv[:,None]
    col,hl=warna(p);p,col=p[~hl],col[~hl];nr=grad(p);q=rotz(p,HC,*HR);z=p[:,2];kep=ss(.196,.212,q[:,2])*(q[:,1]<.02)
    dn=np.linalg.norm(p[:,None]-TP[None,::2],axis=2);it=np.argmin(dn,1)*2;ek=dn.min(1)<.0135;tt=TP[np.minimum(it+2,len(TP)-1)]-TP[np.maximum(it-2,0)];tt/=np.linalg.norm(tt,axis=1,keepdims=True)
    fb=np.stack([p[:,0]*3,np.where(p[:,1]>-.02,.55,.05),-np.ones(len(p))],1);fk=p-kedunia(np.array([NOSE],np.float32))[0]+V(0,-.008,-.004);fk/=np.linalg.norm(fk,axis=1,keepdims=True)
    fl=fb*(1-kep[:,None])+fk*kep[:,None];fl=np.where(ek[:,None],tt,fl);fl+=.22*np.stack([noise(p,90,s) for s in(7,8,9)],1)+r.normal(0,.10,p.shape);fl-=nr*(fl*nr).sum(1,keepdims=True);fl/=np.maximum(np.linalg.norm(fl,axis=1,keepdims=True),1e-6)
    dN=np.linalg.norm(q-V(*NOSE),axis=1);L=.0100+.0035*ss(.05,.03,np.abs(p[:,0]))*ss(-.03,-.05,p[:,1])*ss(.10,.13,z)*(z<.195);L=L*(1-kep)+kep*(.0016+.0062*ss(.012,.052,dN));L=np.where(ek,.0095,L);L=np.where((z<.03)&(p[:,1]<-.02)&~ek,.0035,L);di=np.minimum(ear(q,-1,1),ear(q,1,1))<.0006;L=np.where(q[:,2]>.246,np.where(di,.0125*ss(.279,.250,q[:,2])+.002,.0032),L);fl=np.where((di&(q[:,2]>.244))[:,None],np.stack([-np.sign(q[:,0])*.9,-.5*np.ones(len(q)),.9*np.ones(len(q))],1)/1.37,fl);L*=r.uniform(.65,1.15,len(p))
    lift=.30+.18*r.random(len(p));lift=np.where(ek,.45,lift)
    t=np.linspace(0,1,4)[None,:,None];P=p[:,None]-nr[:,None]*.0004+L[:,None,None]*(fl[:,None]*t*(1-.08*t)+nr[:,None]*lift[:,None,None]*(t-.55*t*t));P[...,2]=np.maximum(P[...,2],.0004)
    return P.astype(np.float32),(col*r.uniform(.82,1.16,(len(p),1))).astype(np.float32)
P,C=helai(260000,1)
# kumis & alis (ruang kepala -> dunia)
K=[]
for s in(-1,1):
    for i in range(9):
        a=V(s*(.0105+.0022*(i%3)),-.0868+.0022*(i%3),.2110-.0021*(i//3));L=rng.uniform(.034,.050);d=V(s*1,-.10+.24*(i%3)/2,.22-.20*(i//3)+rng.normal(0,.05));d/=np.linalg.norm(d);t=np.linspace(0,1,8)[:,None];K.append(kedunia(a+d*L*t+V(0,.012,-.010)*t*t))
    for i in range(4):
        a=V(s*(.010+.003*i),-.0640,.2395);d=V(s*(.5+.15*i),-.35,1);d/=np.linalg.norm(d);t=np.linspace(0,1,8)[:,None];K.append(kedunia(a+d*rng.uniform(.016,.026)*t+V(s*.004,.010,0)*t*t))
E=np.array([kedunia(np.array([e]))[0] for e in EYE])
np.savez('oyen.npz',v=v,f=f.astype(np.int32),cv=cv,P=P,C=C,K=np.array(K,np.float32),E=E.astype(np.float32),ER=ER,HR=np.array(HR));print('helai',len(P),'waktu',round(time.time()-t0,1))
