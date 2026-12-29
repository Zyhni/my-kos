import base64,glob,os
D='/kerja/kos/work/panggang/';o=[]
for f in sorted(glob.glob(D+'*.glb')): o.append(f"{os.path.basename(f)[:-4]}:'{base64.b64encode(open(f,'rb').read()).decode()}'")
open('/kerja/my-kos/tata/perabot.js','w').write('export default{'+',\n'.join(o)+'};');print(len(o),os.path.getsize('/kerja/my-kos/tata/perabot.js')/1e6)
