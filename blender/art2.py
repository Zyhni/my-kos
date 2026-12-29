import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
P='assets/p2/';W='work/'
def crop(n,yaw,pit,fov,w,h):
    a=np.load(f'{W}{n}.npy',mmap_mode='r');H,Wd=a.shape[:2];f=.5*w/math.tan(math.radians(fov/2));X,Y=np.meshgrid(np.arange(w)-w/2,h/2-np.arange(h));d=np.stack([X/f,Y/f,np.ones(X.shape)],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True)
    p=math.radians(pit);y=d[...,1]*math.cos(p)+d[...,2]*math.sin(p);z=-d[...,1]*math.sin(p)+d[...,2]*math.cos(p);lon=np.arctan2(d[...,0],z)+math.radians(yaw);lat=np.arcsin(np.clip(y,-1,1));u=((lon/(2*math.pi)+.5)%1)*(Wd-2);v=(.5-lat/math.pi)*(H-2)
    u0,v0=u.astype(int),v.astype(int);fu,fv=(u-u0)[...,None],(v-v0)[...,None];g=lambda i,j:np.asarray(a[i,j]).astype(np.float32)
    return (g(v0,u0)*(1-fu)+g(v0,u0+1)*fu)*(1-fv)+(g(v0+1,u0)*(1-fu)+g(v0+1,u0+1)*fu)*fv
def tm(c,ev=0,p=50,con=1.15):
    c=np.nan_to_num(c/np.percentile(c,p)*.3*2**ev,posinf=50);c=c*(1+c/9)/(1+c);c=np.clip(c,0,1)**(1/2.2);return np.clip((c-.5)*con+.5,0,1)
def bw(c): return np.repeat((c@[.35,.5,.15])[...,None],3,-1)
def cetak(im,name,m=.09):   # foto dengan tepi kertas putih
    im=Image.fromarray((im*255).astype(np.uint8));w,h=im.size;q=int(min(w,h)*m);o=Image.new('RGB',(w+2*q,h+2*q),'#f4f1ea');o.paste(im,(q,q));o.save(P+name+'.png')
cetak(tm(crop('noordhoek_sunset',118,6,52,1000,1400)),'gunung');cetak(bw(tm(crop('old_tree_in_city_park',118,4,60,1000,1400),.2,50,1.3)),'beringin');cetak(tm(crop('durban_pier_dawn',88,5,42,1400,1000),.3),'kota');cetak(bw(tm(crop('rosendal_park_sunset',240,7,44,1000,1400),-.2,50,1.3)),'pohon');cetak(tm(crop('salt_rock_beach_dusk',75,-4,55,1000,1400)),'pantai');cetak(tm(crop('ingwe_beach_dusk',250,6,55,1400,1000)),'awan')
F=lambda s,w=600:ImageFont.truetype(f'assets/f/ov{w}.ttf',s)
# papan nama: plat hijau tua, huruf putih
r=np.random.default_rng(3);pl=np.ones((500,1600,3))*np.array([.105,.215,.165]);nz=np.asarray(Image.fromarray((r.random((25,80))*255).astype(np.uint8)).resize((1600,500),Image.BICUBIC))/255.;pl*=(.88+.22*nz)[...,None];im=Image.fromarray((np.clip(pl,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im);d.rectangle((26,26,1574,474),outline='#e9e6dc',width=6);d.text((800,212),'My Kos',font=F(262,800),fill='#f3f0e6',anchor='mm');d.text((800,395),'Terima kos harian dan bulanan',font=F(64,500),fill='#f3f0e6',anchor='mm');im.save(P+'papan.png')
for n in('101','201','202','203','301','302','303'):
    im=Image.new('RGB',(300,200),'#17402f');d=ImageDraw.Draw(im);d.rectangle((10,10,289,189),outline='#f1eee4',width=5);d.text((150,106),n,font=F(124,700),fill='#f4f1e8',anchor='mm');im.save(P+f'n{n}.png')
# kalender
im=Image.new('RGB',(900,1300),'#f6f4ee');im.paste(Image.fromarray((tm(crop('noordhoek_sunset',0,3,70,900,560))*255).astype(np.uint8)),(0,0));d=ImageDraw.Draw(im);d.text((60,610),'Januari 2027',font=F(74,600),fill='#22251f')
for i in range(31): c,q=(i+5)%7,(i+5)//7;d.text((95+c*118,770+q*92),str(i+1),font=F(44,500),fill='#a3362a' if c==0 else '#22251f',anchor='mm')
im.save(P+'kalender.png')
# layar laptop: dokumen di atas foto desktop
bg=Image.fromarray((tm(crop('noordhoek_sunset',118,8,80,1280,800))*255).astype(np.uint8));d=ImageDraw.Draw(bg);d.rounded_rectangle((150,60,1130,760),14,fill='#fbfbfa');d.rectangle((150,90,1130,132),fill='#eceae6');d.text((175,75),'Skripsi_bab3_final.docx',font=F(22,500),fill='#444',anchor='lm');random.seed(4)
d.text((640,190),'BAB III',font=F(34,700),fill='#222',anchor='mm');d.text((640,232),'METODE PENELITIAN',font=F(30,700),fill='#222',anchor='mm');y=290
while y<735:
    w=random.choice([760,760,755,758,420]);x=260
    while x<260+w: t=random.randint(18,86);d.rectangle((x,y,min(x+t,260+w),y+9),fill='#6b6b6b');x+=t+9
    y+=24 if w>500 else 40
bg.save(P+'layar.png')
# layar monitor: lini masa sunting foto gelap
im=Image.new('RGB',(1920,1080),'#1b1c1e');im.paste(Image.fromarray((tm(crop('durban_pier_dawn',95,5,60,1340,860),.4)*255).astype(np.uint8)),(290,60));d=ImageDraw.Draw(im);d.rectangle((0,0,260,1080),fill='#242628');d.rectangle((1660,0,1920,1080),fill='#242628')
for i in range(14): d.rounded_rectangle((1690,80+i*66,1890,88+i*66),4,fill='#4b4f53');d.ellipse((1690+(i*53)%180,74+i*66,1712+(i*53)%180,96+i*66),fill='#c9ccd0')
for i in range(9): d.rounded_rectangle((24,70+i*52,200-(i*37)%80,86+i*52),4,fill='#5a5f64')
im.save(P+'game.png')
