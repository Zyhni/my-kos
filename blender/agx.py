import numpy as np
from PIL import Image
D='/kerja/kos/work/lab/'
Min=np.array([[0.842479062253094,0.0423282422610123,0.0423756549057051],[0.0784335999999992,0.878468636469772,0.0784336],[0.0792237451477643,0.0791661274605434,0.879142973793104]])
Mout=np.array([[1.19687900512017,-0.0528968517574562,-0.0529716355144438],[-0.0980208811401368,1.15190312990417,-0.0980434501171241],[-0.0990297440797205,-0.0989611768448433,1.15107367264116]])
def agx(c,sl=1.12,sat=1.12):
    c=c@Min;c=(np.clip(np.log2(np.maximum(c,1e-10)),-12.47393,4.026069)+12.47393)/(4.026069+12.47393)
    x=c;x2=x*x;x4=x2*x2;c=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
    c=np.clip(c,0,1);c=np.clip((c-.435)*sl+.435,0,1)**1.05
    l=(c@np.array([.2126,.7152,.0722]))[...,None];c=l+sat*(c-l);return np.clip(c@Mout,0,1)
if __name__=='__main__':
    Z=np.load(D+'all.npz');z=lambda k:Z[k]
    C=lambda *c:np.array(c,np.float32)
    S=dict(pagi=z('sky')*C(.55,.75,1)*.9+z('pagi')*C(1,.72,.45)*1.2,siang=z('sky')*C(.8,.92,1)*1.6+z('pagi')*C(1,.95,.85)*.7,sore=z('sky')*C(1,.5,.45)*.5+z('sore')*C(1,.42,.15)*1.6,malam=z('sky')*C(.02,.05,.3)*.4+z('ceil')*C(1,1,1)+z('kota')+z('laptop'),tidur=z('sky')*C(.02,.05,.3)*.4+z('kota')+z('tumblr')*C(1,1,1)*1+z('meja')*C(1,1,1),pesta=z('sky')*C(.02,.05,.3)*.4+z('kota')+z('strip')*C(1,.05,.5)*.9+z('laptop'))
    im=np.concatenate([np.concatenate([agx(S[a]),agx(S[b])],1) for a,b in(('pagi','siang'),('sore','malam'),('tidur','pesta'))],0);Image.fromarray((im*255).astype(np.uint8)).save(D+'cek.png')
