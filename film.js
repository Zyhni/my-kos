// Film gulir: 240 gambar render, diputar mengikuti posisi gulir.
const KOS={cl:(a,b,v)=>Math.min(b,Math.max(a,v)),ss:(a,b,v)=>{v=Math.min(1,Math.max(0,(v-a)/(b-a)));return v*v*(3-2*v)},diam:matchMedia('(prefers-reduced-motion:reduce)').matches,$:q=>document.querySelector(q)};
{
const{cl,ss,$}=KOS,N=240,AKHIR=N-1,film=$('.film'),cv=$('#film-c'),x=cv.getContext('2d',{alpha:false}),kamar=$('#kamar'),caps=[...document.querySelectorAll('.cap')];
// posisi gulir -> gambar film. Bagian datar = berhenti sejenak supaya teks terbaca. Sisa gulir terakhir untuk kamar interaktif.
const PETA=[[0,0],[.02,0],[.29,93],[.33,93],[.45,140],[.52,157],[.565,157],[.63,178],[.665,178],[.725,200],[.77,200],[.87,239],[1,239]];
if(KOS.diam){document.documentElement.classList.add('diam');kamar.classList.add('on');addEventListener('load',()=>dispatchEvent(new Event('film-siap')),{once:true})}
else{
let W=0,H=0,cur=0,last=-1,dirty=true,done=0,total=1,T=null,dir=1;
const blob=[],small=[],tepi=[],big=new Map,busy=new Set,HP=Math.min(screen.width,screen.height)<700,S=HP?2:1,KEEP=HP?14:22,AHEAD=HP?10:15;
const NAMA=[['Dapur',0],['Ruang bersama',0],['101',0],['201',0],['202',0],['203',0],['301',0],['302, kosong',1],['303',0]];
const labs=NAMA.map(([n,y])=>{const d=document.createElement('div');d.className='lab'+(y?' y':'');const s=document.createElement('span');s.textContent=n;d.append(s);cv.after(d);return d});
const bongkar=b=>{const t=atob(b),u=new Uint8Array(t.length);for(let q=0;q<t.length;q++)u[q]=t.charCodeAt(q);return new Blob([u],{type:'image/webp'})};
const tick=()=>{done++;const v=done/total;$('#muat b').style.setProperty('--p',v);$('#muat-t').textContent=v<1?`Memuat film ${Math.floor(v*100)}%`:'Gulir untuk masuk';if(v>=1)dispatchEvent(new Event('film-siap'))};
// warna tepi atas dan bawah tiap gambar, untuk mengisi layar tegak
const c8=document.createElement('canvas');c8.width=8;c8.height=8;const x8=c8.getContext('2d',{willReadFrequently:true});
const sampel=(i,b)=>{x8.drawImage(b,0,0,8,8);const q=y=>[...x8.getImageData(0,y,1,1).data].slice(0,3);tepi[i]=[q(0),q(7)]};
const ambil=async n=>{for(let go=0;go<4;go++)try{const q=await fetch(`film/${n}.json`);if(!q.ok)throw 0;const{i,d}=await q.json();
  for(let k=0;k<i.length;k++){blob[i[k]]=bongkar(d[k]);if(n===0){const b=await createImageBitmap(blob[i[k]],{resizeWidth:640,resizeHeight:360});small[i[k]]=b;sampel(i[k],b);dirty=true}}break}catch{await new Promise(r=>setTimeout(r,600))}tick()};
(async()=>{T=await(await fetch('film/titik.json')).json();KOS.titik=T;const order=[...Array(HP?T.hp:T.pak).keys()];total=order.length;const next=async()=>{for(let n;(n=order.shift())!=null;)await ambil(n)};await ambil(order.shift());next();next();next()})();
const decode=()=>{const c=Math.round(cur/S)*S;
 for(const[i,b]of big)if(Math.abs(i-c)>KEEP*S){b.close();big.delete(i)}
 for(let k=0;k<=AHEAD&&busy.size<4;k++)for(const i of k<5?[c+k*dir*S,c-k*dir*S]:[c+k*dir*S])
  if(busy.size<4&&blob[i]&&!big.has(i)&&!busy.has(i)){busy.add(i);createImageBitmap(blob[i]).then(b=>{big.set(i,b);dirty=true},()=>{blob[i]=null}).finally(()=>busy.delete(i))}};
const pick=i=>{for(let k=0;k<4;k++){if(big.has(i-k))return big.get(i-k);if(big.has(i+k))return big.get(i+k)}let b=null,g=1e9;for(let j=0;j<N;j++)if(small[j]&&Math.abs(j-i)<g){g=Math.abs(j-i);b=small[j]}return b};
const size=()=>{W=cv.clientWidth;H=cv.clientHeight;const d=Math.min(devicePixelRatio||1,2,Math.max(1,1920/W));cv.width=Math.round(W*d);cv.height=Math.round(H*d);x.setTransform(d,0,0,d,0,0);x.imageSmoothingQuality='high';dirty=true};
const antara=(k,f)=>{const a=T[k][Math.floor(f)],b=T[k][Math.min(T[k].length-1,Math.floor(f)+1)],u=f%1;return a.map((v,i)=>v*(1-u)+b[i]*u)};
// layar lebar: penuhi layar. Layar tegak: maket diperkecil dan ikut pusat bangunan, lalu membesar penuh saat masuk ruangan
KOS.kotak=f=>{const cover0=Math.max(W,H*16/9),cover=W/H>1.2||!T?cover0*(1+.046*ss(214,238,f)):cover0;if(W/H>1.2||!T)return[(W-cover)/2,(H-cover*9/16)/2,cover,cover*9/16,false];
 const z=2.0-.0*ss(70,100,f)-.45*ss(104,134,f),w0=Math.min(cover,W*z),k=ss(142,156,f),pn=cover-(cover-Math.max(W,H*1.44))*ss(220,238,f),w=w0+(pn-w0)*k,h=w*9/16,p=antara('pusat',f),n302=ss(184,196,f)*(1-ss(204,222,f));
 if(n302){const g=cl(148,209,f),a=T.label[Math.floor(g)],b=T.label[Math.floor(g)+1]||a;p[0]+=(a[14]+(b[14]-a[14])*(g%1)-p[0])*n302}
 const l=cl(W-w,0,W*.5-w*p[0]),t0=H*.65-h*.5,t=t0+((H-h)/2*(1-ss(220,238,f))-t0)*Math.max(k,.55*ss(40,100,f));return[l,t,w,h,h<H-2]};
const rgb=(c,a=1)=>`rgba(${c.map(Math.round)},${a})`;
const draw=f=>{
 const i=Math.floor(f/S)*S,u=(f-i)/S,A=big.get(i),B=big.get(i+S),[l,t,w,h,isi]=KOS.kotak(f),a=A||pick(i);if(!a)return;
 x.globalAlpha=1;let c0,c1;
 if(isi){let j=Math.round(f/4)*4;while(j>0&&!tepi[j])j-=4;const q=tepi[Math.floor(f/4)*4]||tepi[j],r=tepi[Math.min(236,Math.floor(f/4)*4+4)]||q;if(q){const m=(f%4)/4;c0=q[0].map((v,n)=>v*(1-m)+r[0][n]*m);c1=q[1].map((v,n)=>v*(1-m)+r[1][n]*m);const ab=c1[0]*.3+c1[1]*.59+c1[2]*.11;c1=c1.map(v=>(v*.5+ab*.5)*.82);let g=x.createLinearGradient(0,0,0,Math.max(1,t));g.addColorStop(0,rgb(c0.map(v=>v*.62)));g.addColorStop(1,rgb(c0));x.fillStyle=g;x.fillRect(0,0,W,t+h/2);g=x.createLinearGradient(0,t+h,0,Math.max(t+h+1,H));g.addColorStop(0,rgb(c1));g.addColorStop(.55,rgb(c1.map((v,n)=>v*.25+[10,16,14][n]*.75)));x.fillStyle=g;x.fillRect(0,t+h/2,W,H)}}
 x.drawImage(a,l,t,w,h);const mix=ss(.2,.8,u);if(A&&B&&mix>.01){x.globalAlpha=mix;x.drawImage(B,l,t,w,h);x.globalAlpha=1}
 if(c0){let g=x.createLinearGradient(0,t-1,0,t+h*.12);g.addColorStop(0,rgb(c0));g.addColorStop(1,rgb(c0,0));x.fillStyle=g;x.fillRect(0,t-1,W,h*.12);g=x.createLinearGradient(0,t+h+1,0,t+h*.80);g.addColorStop(0,rgb(c1));g.addColorStop(1,rgb(c1,0));x.fillStyle=g;x.fillRect(0,t+h*.80,W,h*.20+1)}
 const p=T?.label[Math.round(f)];labs.forEach((d,n)=>{const g=n/3|0,on=p&&[[152,163],[173,184],[195,206]].some(([a,b],m)=>m===g&&f>a&&f<b);d.style.opacity=on?1:0;d.style.visibility=on?'visible':'hidden';if(p)d.style.transform=`translate(${l+w*p[2*n]}px,${t+h*p[2*n+1]}px)`});
 KOS.kucingFilm?.(f<=22&&T?antara('kucing',f):null,l,t,w,h);
};
const at=v=>{let k=0;while(k<PETA.length-2&&v>PETA[k+1][0])k++;const[a,b]=PETA[k],[c,d]=PETA[k+1],u=cl(0,1,(v-a)/(c-a));return b+(d-b)*(u-Math.sin(u*Math.PI*2)/(Math.PI*2)*.5)};
let then=0,vy=-1,still=0;const kepala=$('#kepala');
const loop=now=>{const dt=Math.min(50,now-then||16);then=now;const r=film.getBoundingClientRect(),v=cl(0,1,-r.top/(r.height-H)),y=scrollY;still=y===vy?still+dt:0;vy=y;let goal=at(v);if(still>120)goal=Math.round(goal/S)*S;if(v>.88)goal=S>1?238:AKHIR;
 if(r.bottom>-50){
  if(Math.abs(goal-cur)>.05)dir=goal>cur?1:-1;cur+=(goal-cur)*(1-Math.exp(-dt/130));if(Math.abs(goal-cur)<.01)cur=goal;decode();
  if(cur!==last||dirty){dirty=false;last=cur;draw(cur);
   for(const c of caps){const[a,b]=c.dataset.r.split(',').map(Number),o=cur>a&&cur<b;c.style.opacity=+o;c.style.visibility=o?'visible':'hidden'}
   $('#muat').style.opacity=done<total?1:1-ss(1,6,cur);
   const on=cur>237.4&&KOS.siapLampu;kamar.classList.toggle('on',!!on);KOS.lampuAktif?.(!!on)}
  else if(cur>237.4&&KOS.siapLampu&&!kamar.classList.contains('on')){kamar.classList.add('on');KOS.lampuAktif?.(true)}
 }else KOS.lampuAktif?.(false);
 if(r.bottom>60){kepala.classList.add('teduh','malam');kepala.style.background=''}else{kepala.classList.remove('teduh');KOS.warnaKepala?.()}
 requestAnimationFrame(loop)};
KOS.film={get f(){return cur},ke:q=>{let k=PETA.findIndex(([,b],i)=>b>=q&&i);return PETA[k][0]}};
const ro=new ResizeObserver(size);ro.observe(cv);size();requestAnimationFrame(loop);
}
}
