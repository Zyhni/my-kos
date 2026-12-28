# ubah EXR lampu -> webp + data skala
import numpy as np,json,subprocess,os
from PIL import Image
D='/kerja/kos/work/lab/';O='/kerja/my-kos/lampu/'
Z=np.load(D+'all.npz');J=json.load(open(D+'titik.json'));S={}
for k in Z.files:
    a=np.maximum(Z[k],0);s=float({'mask':1,'sky':3.1}.get(k,min(a.max(),max(np.percentile(a,99.93),.05))));S[k]=round(s,4)
    Image.fromarray((np.clip(a/s,0,1)**(1/2.4)*255+.5).astype(np.uint8)).save(O+k+'.webp',quality=92,method=5)
json.dump({'skala':S,'titik':J},open(O+'data.json','w'));print(S,sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6)
