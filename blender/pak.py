# susun film/*.json + titik.json. Bingkai yang belum jadi memakai tetangga terdekat.
import os,glob,subprocess,base64,json,sys
from concurrent.futures import ThreadPoolExecutor
D='/kerja/my-kos/film/';W='work/webp/';os.makedirs(W,exist_ok=True);Q=sys.argv[1] if len(sys.argv)>1 else '80'
have=sorted(int(os.path.basename(p)[:3]) for p in glob.glob('work/seq/*.png'))
def c(i):
    s,o=f'work/seq/{i:03d}.png',f'{W}{i:03d}.webp'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(s): subprocess.run(['nice','ffmpeg','-v','error','-y','-threads','1','-i',s,'-vf','unsharp=3:3:0.35','-c:v','libwebp','-quality',Q,'-compression_level','5',o],check=True)
with ThreadPoolExecutor(4) as p: list(p.map(c,have))
src=lambda i:min(have,key=lambda h:abs(h-i))
a=[i for i in range(240) if i%4==0];b=[i for i in range(240) if i%4==2];o=[i for i in range(240) if i%2];b=b if 238 in b else b
P=[a]+[b[j:j+20] for j in range(0,60,20)]+[o[j:j+20] for j in range(0,120,20)]
for f in glob.glob(D+'*'): os.remove(f)
for n,ix in enumerate(P): json.dump({'i':ix,'d':[base64.b64encode(open(f'{W}{src(i):03d}.webp','rb').read()).decode() for i in ix]},open(f'{D}{n}.json','w'))
t=json.load(open('work/titik.json'));t.update(pak=len(P),hp=4);json.dump(t,open(D+'titik.json','w'),separators=(',',':'))
print('asli',len(have),'dari 240, paket',len(P),round(sum(os.path.getsize(D+f) for f in os.listdir(D))/1e6,1),'MB')
