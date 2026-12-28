import bpy,numpy as np,json,sys,os
from PIL import Image
D='/kerja/kos/work/lab/';A={}
for f in os.listdir(D):
    if f.endswith('.exr'):
        i=bpy.data.images.load(D+f);i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);A[f[:-4]]=a.reshape(h,w,4)[::-1,:,:3].copy()
np.savez(D+'all.npz',**A)
for k,a in A.items(): print(k,a.shape,a.mean().round(4),np.percentile(a,[50,99,99.9]).round(3),a.max().round(2))
