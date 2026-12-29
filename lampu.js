// Kamar interaktif: tiap sumber cahaya dirender terpisah di Blender, lalu dijumlahkan di shader.
{
const{cl,ss,$,diam}=KOS,cv=$('#lampu-c'),wadah=$('#kamar'),KUNCI=['sky','pagi','sore','ceil','meja','tumblr','strip','laptop','kota','mask'];
const LAMPU={ceil:{n:'Lampu kamar',w:9,on:1},meja:{n:'Lampu meja',w:5,on:0},tumblr:{n:'Lampu tumblr',w:4,on:1},strip:{n:'Lampu LED',w:12,on:0},laptop:{n:'Laptop',w:45,on:1}};
const LED=['#ff2f7d','#7a3cff','#1f6bff','#16d9a0','#ff7a1a'],lin=h=>[1,3,5].map(i=>(parseInt(h.slice(i,i+2),16)/255)**2.2);
const s={jam:19,hujan:false,led:LED[0]};let geser=0;
const SUASANA={Pagi:{jam:7,on:[]},Sore:{jam:16.75,on:['laptop']},Belajar:{jam:20,on:['meja','laptop']},Pesta:{jam:22,on:['strip','laptop','tumblr'],led:0},Tidur:{jam:23.5,on:['tumblr']},Begadang:{jam:2,on:['strip','laptop'],led:1}};
// jam -> warna langit atas, langit bawah, cahaya masuk (rgb), matahari pagi, matahari sore, jendela kota
const L=[[0,[.004,.007,.022],[.022,.026,.06],[.07,.09,.16],0,0,.6],[4.5,[.007,.012,.04],[.05,.05,.10],[.08,.10,.19],0,0,.55],[5.7,[.10,.15,.34],[.75,.42,.32],[1.8,1.6,1.9],0,0,.5],[6.6,[.25,.42,.80],[1,.75,.55],[5.4,5,5.2],5,0,.05],[8,[.22,.45,.90],[.78,.88,1],[10,10.1,9.9],7,0,0],[10.5,[.17,.42,.90],[.65,.82,1],[14,13.2,13.1],2,0,0],[12,[.16,.40,.90],[.60,.80,1],[15.2,14,13.8],0,0,0],[14.3,[.17,.42,.90],[.68,.82,1],[13,12.5,11.8],0,2.2,0],[16.5,[.28,.42,.75],[1,.78,.54],[8.6,7.2,5.8],0,6,0],[17.6,[.28,.24,.46],[.95,.42,.22],[4.2,2.8,2.3],0,4,.3],[18.3,[.10,.10,.22],[.50,.23,.20],[1,.75,.9],0,0,.8],[19.2,[.007,.013,.028],[.015,.024,.038],[.07,.10,.24],0,0,1],[24,[.004,.007,.022],[.022,.026,.06],[.07,.09,.16],0,0,.6]];
const langit=j=>{let k=0;while(k<L.length-2&&j>L[k+1][0])k++;const a=L[k],b=L[k+1],u=ss(0,1,(j-a[0])/(b[0]-a[0])),m=(p,q)=>Array.isArray(p)?p.map((v,i)=>v*(1-u)+q[i]*u):p*(1-u)+q*u;return a.slice(1).map((v,i)=>m(v,b[i+1]))};
const jamT=j=>{j=j%24;return`${String(Math.floor(j)).padStart(2,'0')}.${String(Math.round(j%1*60)).padStart(2,'0')}`};
// ---- kontrol
const T=$('#waktu'),titik=$('#titik'),tmb={};
$('#suasana').innerHTML=Object.keys(SUASANA).map(k=>`<button class="pil" data-s="${k}" aria-pressed="false">${k}</button>`).join('');
$('#led').innerHTML=LED.map((c,i)=>`<button class="warna" style="--w:${c}" data-l="${i}" aria-pressed="false" aria-label="Warna LED ${['pink','ungu','biru','hijau','jingga'][i]}"></button>`).join('');
let anim=null;
const tampil=()=>{T.value=s.jam;$('#waktu-t').textContent=jamT(s.jam);const on=Object.values(LAMPU).filter(l=>l.on),w=on.reduce((a,l)=>a+l.w,0),rp=Math.round(w*8/1000*1352/10)*10;
 $('#listrik').textContent=on.length?`${on.length} alat menyala, ${w} watt. Dipakai 8 jam kira-kira Rp ${rp.toLocaleString('id-ID')}.`:'Semua mati. Token listrik aman.';
 for(const[k,b]of Object.entries(tmb)){b.classList.toggle('on',!!LAMPU[k].on);b.setAttribute('aria-pressed',!!LAMPU[k].on)}
 document.querySelectorAll('#led button').forEach((b,i)=>b.setAttribute('aria-pressed',!!LAMPU.strip.on&&LED[i]===s.led));$('#hujan').setAttribute('aria-pressed',s.hujan);jalan()};
const pilih=k=>document.querySelectorAll('#suasana button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===k));
T.addEventListener('input',()=>{anim=null;s.jam=+T.value;pilih();tampil()});
$('#suasana').addEventListener('click',e=>{const k=e.target.dataset.s;if(!k)return;const m=SUASANA[k];for(const l in LAMPU)LAMPU[l].on=m.on.includes(l)?1:0;if(m.led!=null)s.led=LED[m.led];let d=m.jam-s.jam;anim={a:s.jam,d,t:0};if(diam){s.jam=m.jam;anim=null}pilih(k);tampil()});
$('#led').addEventListener('click',e=>{const i=e.target.dataset.l;if(i==null)return;const sama=LAMPU.strip.on&&s.led===LED[i];LAMPU.strip.on=sama?0:1;s.led=LED[i];pilih();tampil()});
$('#hujan').addEventListener('click',()=>{s.hujan=!s.hujan;Suara.hujan(s.hujan);tampil()});
// ---- suara (hanya setelah ditekan)
const Suara={c:null,buka(){try{this.c??=new(self.AudioContext||self.webkitAudioContext);this.c.resume()}catch{}return this.c},
 hujan(on){const c=this.buka();if(!c)return;if(!this.h){const b=c.createBuffer(2,c.sampleRate*4,c.sampleRate);for(let ch=0;ch<2;ch++){const d=b.getChannelData(ch);let a=0;for(let i=0;i<d.length;i++){const r=Math.random()*2-1;a=a*.96+r*.04;d[i]=r*.16+a*1.1+(Math.random()<.0006?(Math.random()-.5)*1.3:0)}}const n=c.createBufferSource();n.buffer=b;n.loop=true;const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=2600;this.h=c.createGain();this.h.gain.value=0;n.connect(f).connect(this.h).connect(c.destination);n.start()}this.h.gain.setTargetAtTime(on?.20:0,c.currentTime,.5)},
 petik(){const c=this.buka();if(!c)return;const A=[[261.6,329.6,392,523.3],[220,329.6,440,523.3],[349.2,440,523.3,698.5],[392,493.9,587.3,784]],k=A[(this.n=(this.n??-1)+1)%4];k.forEach((f,i)=>{const N=Math.round(c.sampleRate/f),b=c.createBuffer(1,c.sampleRate*1.8,c.sampleRate),d=b.getChannelData(0);for(let j=0;j<d.length;j++)d[j]=j<N?Math.random()*2-1:(d[j-N]+d[j-N+1||0])*.4975;const q=c.createBufferSource(),g=c.createGain();q.buffer=b;g.gain.value=.22;q.connect(g).connect(c.destination);q.start(c.currentTime+i*.045)})},
 klik(){const c=this.buka();if(!c)return;const o=c.createOscillator(),g=c.createGain();o.type='square';o.frequency.value=160;g.gain.setValueAtTime(.05,c.currentTime);g.gain.exponentialRampToValueAtTime(.0001,c.currentTime+.04);o.connect(g).connect(c.destination);o.start();o.stop(c.currentTime+.05)}};KOS.suara=Suara;
// ---- webgl
let gl,U={},siap=false,D=null,aktif=false,raf=0,W=0,H=0,kotak=[0,0,1,1],kilat=0,then=0,sibuk=0;const v={};
const FS=`precision highp float;varying vec2 p;uniform vec4 box;uniform vec2 px;uniform float t,rain,flash,star;uniform vec3 top,bot,amb,led;uniform float I[7];uniform float K[9];
uniform sampler2D sky,pagi,sore,ceil_,meja,tumblr,strip,laptop,kota,mask;
vec3 g(sampler2D s,vec2 u,float k){return pow(texture2D(s,u).rgb,vec3(2.4))*k;}
float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 agx(vec3 c){c=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104)*c;
c=clamp(log2(max(c,1e-10)),-12.47393,4.026069);c=(c+12.47393)/16.5;vec3 x=c*c,y=x*x;c=15.5*y*x-40.14*y*c+31.96*y-6.868*x*c+.4298*x+.1191*c-.00232;
c=pow(clamp((clamp(c,0.,1.)-.435)*1.12+.435,0.,1.),vec3(1.05));float l=dot(c,vec3(.2126,.7152,.0722));c=l+1.14*(c-l);
return mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116)*c;}
void main(){vec2 u=(p*px-box.xy)/box.zw;float m=texture2D(mask,u).r;m=smoothstep(.2,.8,m);vec2 uk=u;
 float kaca=0.;if(m>.01&&rain>.01){vec2 q=u*vec2(130.,58.);float kol=floor(q.x);q.y-=t*(.25+1.1*h(vec2(kol,3.)))+h(vec2(kol,9.))*40.;float d=h(vec2(kol,floor(q.y)));vec2 l=fract(q)-vec2(.5,.62);l.y*=.8+.5*step(0.,l.y);float r=smoothstep(.40,.0,length(l))*step(.80,d);float ekor=smoothstep(.16,.0,abs(l.x))*smoothstep(-.62,.1,l.y)*step(l.y,.1)*step(.80,d);
  uk+=rain*(l*r*vec2(.010,.016)+vec2(l.x*ekor*.006,0.));kaca=rain*(r*smoothstep(.0,-.25,l.y)*.55+ekor*.16);}
 vec3 s=g(sky,u,K[0]);vec3 c=s*amb*(1.-m)*(1.+flash*6.);
 float y=clamp((u.y-.20)/.30,0.,1.);vec3 L=mix(top,bot,pow(y,1.3));
 float aw=smoothstep(.48,.78,n(u*vec2(16.,34.)+vec2(t*.05,0.))*.65+n(u*vec2(40.,70.)+t*.03)*.35);L=mix(L,mix(L,vec3(dot(L,vec3(.6)))*1.25+.02,.75),aw*.75);
 vec2 b=u*vec2(300.,169.),bi=floor(b);b=fract(b)-.5;L+=star*step(.982,h(bi))*smoothstep(.34,.0,length(b))*1.6*(1.-y)*(.5+.5*sin(t*2.+h(bi)*40.))*(1.-aw);
 if(abs(u.x-.5)>.42)L=bot*.3;
 L=mix(L,vec3(dot(L,vec3(.33)))*vec3(.62,.70,.85),rain*.72)+flash*vec3(.8,.85,1.3);
 float tetes=0.;if(rain>.01&&m>.01)for(int k=0;k<3;k++){float z=float(k),sk=150.+z*70.,a=u.x*sk+u.y*(10.+z*4.)+z*17.,ko=floor(a),y1=u.y*(9.+z*4.)-t*(11.+z*3.+3.*h(vec2(ko,z)));tetes+=step(.74,h(vec2(ko,floor(y1)+z*9.)))*smoothstep(0.,.75,fract(y1))*smoothstep(1.,.92,fract(y1))*smoothstep(.5,.12,abs(fract(a)-.5))*(.95-z*.22);}
 c+=m*(g(sky,uk,1.)*L*2.1+(tetes*.8+kaca)*rain*(.045+.36*dot(L,vec3(.33))));
 c+=g(pagi,u,K[1])*vec3(1.,.74,.46)*I[0]*(1.-.93*rain)+g(sore,u,K[2])*vec3(1.,.42,.15)*I[1]*(1.-.93*rain);
 c+=g(ceil_,u,K[3])*I[2]*vec3(.332,.409,.67)+g(meja,u,K[4])*I[3]*2.7+g(tumblr,u,K[5])*I[4]*.589*(1.+1.7*(1.-I[2]))+g(strip,u,K[6])*led*I[5]+g(laptop,u,K[7])*I[6]*.36*(1.+1.2*(1.-I[2]))+g(kota,uk,K[8])*star*.56*(1.+1.8*(1.-I[2]));
 c=pow(clamp(agx(c),0.,1.),vec3(1.));c+=(h(gl_FragCoord.xy+fract(t))-.5)/200.;gl_FragColor=vec4(c,1.);}`;
const mulai=async()=>{
 try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'high-performance'});if(!gl)throw Error('webgl');
 const sh=(k,q)=>{const o=gl.createShader(k);gl.shaderSource(o,q);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o},P=gl.createProgram();
 gl.attachShader(P,sh(gl.VERTEX_SHADER,'attribute vec2 a;varying vec2 p;void main(){p=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}'));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(P));gl.useProgram(P);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(P,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 for(const k of['box','px','t','rain','flash','star','top','bot','amb','led','I','K'])U[k]=gl.getUniformLocation(P,k);
 D=await(await fetch('lampu/data.json')).json();const kecil=Math.min(screen.width,screen.height)<700;
 await Promise.all(KUNCI.map(async(k,i)=>{const b=await(await fetch(`lampu/${k}.webp`)).blob(),m=await createImageBitmap(b,kecil?{resizeWidth:1440,resizeHeight:810,colorSpaceConversion:'none'}:{colorSpaceConversion:'none'});
  await new Promise(r=>requestAnimationFrame(r));gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m);for(const[q,z]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,q,z);
  gl.uniform1i(gl.getUniformLocation(P,k==='ceil'?'ceil_':k),i);m.close()}));
 gl.uniform1fv(U.K,KUNCI.slice(0,9).map(k=>D.skala[k]));pasang();siap=true;KOS.siapLampu=true;ukur();tampil();
 // gambar sekali di balik layar supaya kemunculan pertamanya tidak tersendat
 if(!aktif){aktif=true;gambar(performance.now());aktif=false;gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4))}
 
 }catch(e){console.error(e);wadah.classList.add('gagal');cv.replaceWith(Object.assign(new Image,{src:'foto/k202.webp',alt:'Kamar 202 di malam hari',style:'position:absolute;inset:0;width:100%;height:100%;object-fit:cover'}));KOS.siapLampu=true}
};
const gelembung=(x,y,t,ibu)=>{const g=document.createElement('div');g.className='gelembung';g.textContent=t;g.style.left=x+'px';g.style.top=y+'px';ibu.append(g);setTimeout(()=>g.remove(),1700)};KOS.gelembung=gelembung;
let jamEl,mutu=1,lambat=0;
const pasang=()=>{const q=D.titik;
 for(const k in LAMPU){const b=document.createElement('button');b.innerHTML=`<span>${LAMPU[k].n}</span>`;b.setAttribute('aria-label',LAMPU[k].n);b.addEventListener('click',()=>{LAMPU[k].on^=1;Suara.klik();pilih();tampil()});tmb[k]=b;b._p=k==='strip'?[q.strip[0],Math.max(.055,q.strip[1])]:q[k];titik.append(b)}
 const u=document.createElement('button');u.innerHTML='<span>Petik ukulele</span>';u.setAttribute('aria-label','Petik ukulele');u._p=q.uku;u.addEventListener('click',()=>{Suara.petik();const r=u.getBoundingClientRect(),w=wadah.getBoundingClientRect();gelembung(r.left-w.left,r.top-w.top-40,['Jreng','Jreeng','Jrang','Jreng jreng'][Suara.n%4]||'Jreng',wadah)});titik.append(u);
 const c=document.createElement('button');c.id='kucing-lab';c.className='oy';c.setAttribute('aria-label','Kucing oren di karpet');c._p=q.kucing;c.style.cssText='width:70px;height:84px;margin:-46px 0 0 -35px';c.addEventListener('click',()=>{const r=c.getBoundingClientRect(),w=wadah.getBoundingClientRect();gelembung(r.left-w.left+30,r.top-w.top-24,'Meong',wadah);KOS.oyen?.('kamar')});titik.append(c);
 jamEl=document.createElementNS('http://www.w3.org/2000/svg','svg');jamEl.id='jam';jamEl.setAttribute('viewBox','-50 -50 100 100');jamEl.innerHTML='<g stroke="#17171b" stroke-linecap="round"><line id="j1" y2="-24" stroke-width="6"/><line id="j2" y2="-36" stroke-width="4"/></g><circle r="4.5" fill="#17171b"/>';titik.append(jamEl)};
const ukur=()=>{W=cv.clientWidth||innerWidth;H=cv.clientHeight||innerHeight;const d=Math.min(devicePixelRatio||1,1.5,Math.max(1,1920/W))*mutu;cv.width=Math.round(W*d);cv.height=Math.round(H*d);if(!gl)return;gl.viewport(0,0,cv.width,cv.height);
 const tegak=W/H<=1.2,w=Math.max(W,H*(tegak?1.44:16/9))*(tegak?1:1.046),h=w*9/16,maks=(w-W)/2;geser=cl(-maks,maks,geser);kotak=[(W-w)/2+geser,tegak?0:(H-h)/2,w,h];
 for(const b of titik.children)if(b._p){b.style.left=kotak[0]+w*b._p[0]+'px';b.style.top=kotak[1]+h*b._p[1]+'px'}
 if(jamEl){const q=D.titik,r=w*(q.jamr[0]-q.jam[0]);jamEl.style.cssText=`left:${kotak[0]+w*q.jam[0]-r}px;top:${kotak[1]+h*q.jam[1]-r}px;width:${2*r}px;height:${2*r}px`}jalan()};
// geser ke samping di layar sempit
let g0=null;wadah.addEventListener('pointerdown',e=>{if(e.target.closest('.panel,button'))return;g0=[e.clientX,geser]});addEventListener('pointermove',e=>{if(!g0)return;geser=g0[1]+e.clientX-g0[0];ukur()});for(const k of['pointerup','pointercancel'])addEventListener(k,()=>g0=null);
const gambar=now=>{raf=0;if(!siap||!aktif)return;const nyata=now-then||16,dt=Math.min(60,nyata);then=now;
 // perangkat lambat: turunkan resolusi pelan-pelan, bukan kelancarannya
 if(nyata<900){lambat=nyata>34?lambat+1:Math.max(0,lambat-.5);if(lambat>7&&mutu>.45){lambat=0;mutu*=.75;ukur()}}
 if(anim){anim.t=Math.min(1,anim.t+Math.min(400,nyata)/1100);s.jam=anim.a+anim.d*ss(0,1,anim.t);T.value=s.jam;$('#waktu-t').textContent=jamT(Math.round(s.jam*4)/4);if(anim.t>=1){s.jam=anim.a+anim.d;anim=null;tampil()}}
 const[top,bot,amb,pagi,sore,kota]=langit(s.jam),e=diam?1:1-Math.exp(-dt/140);let gerak=0;const ke=(k,z)=>{const o=v[k]??z;v[k]=o+(z-o)*e;if(Math.abs(z-v[k])>.002)gerak=1;else v[k]=z;return v[k]};
 const hj=ke('hj',s.hujan?1:0);if(s.hujan&&!diam&&Math.random()<dt/14000)kilat=1;kilat*=Math.exp(-dt/110);if(kilat<.004)kilat=0;const ld=lin(s.led);
 gl.uniform4f(U.box,...kotak);gl.uniform2f(U.px,W,H);gl.uniform1f(U.t,(now/1000)%600);gl.uniform1f(U.rain,hj);gl.uniform1f(U.flash,kilat);gl.uniform1f(U.star,kota);gl.uniform3f(U.top,...top);gl.uniform3f(U.bot,...bot);gl.uniform3f(U.amb,...amb.map(q=>q*(1-.42*hj)));gl.uniform3f(U.led,ke('r',ld[0]),ke('g',ld[1]),ke('b',ld[2]));
 gl.uniform1fv(U.I,[pagi,sore,ke('ceil',LAMPU.ceil.on),ke('meja',LAMPU.meja.on),ke('tumblr',LAMPU.tumblr.on),ke('strip',LAMPU.strip.on),ke('laptop',LAMPU.laptop.on)]);gl.drawArrays(gl.TRIANGLES,0,3);
 $('#j1')?.setAttribute('transform',`rotate(${s.jam%12*30})`);$('#j2')?.setAttribute('transform',`rotate(${s.jam%1*360})`);
 if(!diam||gerak||anim)raf=requestAnimationFrame(gambar)};
const jalan=()=>{if(!raf&&aktif&&siap)raf=requestAnimationFrame(gambar)};
let intip=false;KOS.lampuAktif=a=>{if(a===aktif)return;aktif=a;if(a){ukur();jalan();if(!intip&&!diam&&W<700){intip=true;let t=0;const f=()=>{t+=1/70;if(g0||t>=1){if(!g0){geser=0;ukur()}return}geser=Math.sin(t*Math.PI*2)*70*(1-t);ukur();requestAnimationFrame(f)};f()}}if(!a&&Suara.h)Suara.h.gain.setTargetAtTime(0,Suara.c.currentTime,.4);else if(a&&s.hujan)Suara.hujan(true)};
KOS.kamarNyata={s,LAMPU,tampil};
const ro=new ResizeObserver(ukur);ro.observe(cv);addEventListener('film-siap',mulai,{once:true});if(diam)addEventListener('film-siap',()=>KOS.lampuAktif(true));
}
