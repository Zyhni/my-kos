from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
P='assets/p/';B='#2443e0';K='#ffc4d3';Y='#ffd21f';W='#fffaf5';I='#14205e';T='#ff5a3c'
def F(s,w=800):
    f=ImageFont.truetype('assets/f/gab.ttf',s);f.set_variation_by_axes([w]);return f
def new(w,h,c): im=Image.new('RGB',(w,h),c);return im,ImageDraw.Draw(im)
def ct(d,x,y,t,f,c,a='mm'): d.text((x,y),t,font=f,fill=c,anchor=a)
def key(d,x,y,s,c,h):
    d.ellipse((x-s,y-s,x+s,y+s),fill=c);d.ellipse((x-s*.42,y-s*.42,x+s*.42,y+s*.42),fill=h);d.rounded_rectangle((x+s*.8,y-s*.2,x+s*3.2,y+s*.2),s*.1,fill=c);d.rectangle((x+s*2.2,y,x+s*2.5,y+s*.7),fill=c);d.rectangle((x+s*2.8,y,x+s*3.1,y+s*.55),fill=c)
# papan nama
im,d=new(1600,500,B);ct(d,800,215,'My Kos',F(330,900),W);ct(d,800,428,'Terima kos harian dan bulanan',F(66,600),Y);im.save(P+'papan.png')
# poster 1: matahari & laut
im,d=new(700,1000,K);d.ellipse((120,170,580,630),fill=T)
for i in range(9): d.rounded_rectangle((60+i*6,560+i*42,640-i*14,580+i*42),10,fill=B)
ct(d,350,90,'Pulang',F(120,900),B);im.save(P+'poster1.png')
# poster 2: kucing oyen
im,d=new(700,1000,Y)
d.ellipse((170,480,530,1080),fill='#f08a24');d.ellipse((190,300,510,600),fill='#f08a24')
d.polygon([(200,390),(205,235),(320,320)],fill='#f08a24');d.polygon([(500,390),(495,235),(380,320)],fill='#f08a24')
for x in(275,425): d.ellipse((x-34,400,x+34,468),fill=W);d.ellipse((x-14,412,x+14,462),fill=I)
d.polygon([(335,490),(365,490),(350,508)],fill=T)
for y in(640,710,780): d.arc((230,y-60,470,y+40),20,160,fill='#c9620d',width=22)
for s in(-1,1):
    for k in(-1,0,1): d.line((350+s*60,505+k*8,350+s*190,495+k*30),fill=W,width=6)
ct(d,350,130,'Oyen',F(190,900),B);im.save(P+'poster2.png')
# poster 3: tipografi
im,d=new(700,1000,B);y=70
for t in('besok','aja','deh'): d.text((50,y),t,font=F(270 if t!='besok' else 235,900),fill=K);y+=250
key(d,130,900,60,Y,B);im.save(P+'poster3.png')
# poster 4 band fiktif
im,d=new(700,1000,T)
for r in range(330,30,-50): d.ellipse((350-r,430-r,350+r,430+r),fill=[I,K][(r//50)%2])
ct(d,350,840,'Anak Lantai 3',F(96,900),W);ct(d,350,925,'konser di atap, malam ini',F(46,600),W);im.save(P+'poster4.png')
# kalender
im,d=new(600,800,W);d.rectangle((0,0,600,250),fill=B);ct(d,300,125,'Januari',F(120,800),W)
for i in range(31):
    c,r=(i+4)%7,(i+4)//7;x,y=70+c*77,330+r*78
    if i==4: d.ellipse((x-34,y-34,x+34,y+34),outline=T,width=7)
    ct(d,x,y,str(i+1),F(42,600),T if c==6 else I)
im.save(P+'kalender.png')
# layar laptop
im,d=new(1280,800,I);d.rounded_rectangle((60,60,820,740),26,fill=W);d.rounded_rectangle((60,60,820,130),26,fill=K);ct(d,110,96,'Skripsi bab 3 final banget v7',F(38,700),I,'lm')
for i in range(11): d.rounded_rectangle((110,180+i*48,110+[620,580,640,300,600,630,560,610,420,590,250][i],200+i*48),8,fill='#b9bfd9')
d.rounded_rectangle((860,60,1220,400),26,fill=T);d.ellipse((960,120,1120,280),fill=Y);d.rounded_rectangle((900,320,1180,336),8,fill=W);d.rounded_rectangle((860,440,1220,740),26,fill=B);ct(d,1040,590,'23.47',F(120,800),W);im.save(P+'layar.png')
im,d=new(1280,720,'#1a0f3c')
for i in range(40):
    random.seed(i);x,y=random.random()*1280,random.random()*400;d.ellipse((x,y,x+5,y+5),fill=W)
d.polygon([(0,720),(0,520),(300,420),(620,560),(900,380),(1280,540),(1280,720)],fill='#3b2a9c');d.ellipse((930,90,1100,260),fill=K);d.rectangle((0,640,1280,720),fill=T);d.rounded_rectangle((560,560,640,640),14,fill=Y);im.save(P+'game.png')
# nomor kamar
for n in('101','201','202','203','301','302','303'):
    im,d=new(300,200,Y);ct(d,150,100,n,F(130,800),I);im.save(P+f'n{n}.png')
# keset
im,d=new(900,500,'#7a4a2c');d.rounded_rectangle((30,30,870,470),30,outline='#e8c79a',width=14);ct(d,450,250,'Lepas sandal ya',F(105,800),'#e8c79a');im.save(P+'keset.png')
# buku-buku
