// Penata kamar 3D (three.js)
const{$,rp,diam}=KOS,papan=$('#papan3d'),pesan=$('#pesan3d'),alat=$('#alat');
const UK={a:{n:'3 × 3 m',w:3,d:3,h:900000},b:{n:'3 × 3,5 m',w:3,d:3.5,h:950000},c:{n:'4 × 4 m',w:4,d:4,h:1350000}};
const DND=[['Pink','#ffc4d3'],['Biru','#a9c8ff'],['Kuning','#ffe08a'],['Hijau','#bfe3c0'],['Ungu','#cfc8ff'],['Putih','#f7f1ea']];
// n nama, h sewa sebulan (0 = sudah termasuk), f alas [lebar, dalam], m bahan yang bisa diganti warnanya
const B={kasur:{n:'Kasur',h:0,f:[1.06,2.02],m:'kain'},meja:{n:'Meja belajar',h:0,f:[1.1,.54]},kursi:{n:'Kursi',h:0,f:[.44,.46],m:'krs'},lemari:{n:'Lemari',h:0,f:[.9,.55],m:'putih'},kursimalas:{n:'Kursi santai',h:60000,f:[.72,.84]},rak:{n:'Rak buku',h:35000,f:[.82,.3]},gantungan:{n:'Gantungan',h:20000,f:[.86,.44]},kulkas:{n:'Kulkas',h:90000,f:[.56,.56],m:'klk'},dispenser:{n:'Dispenser',h:30000,f:[.32,.36]},ricecooker:{n:'Magic com',h:25000,f:[.6,.4]},kipas:{n:'Kipas',h:20000,f:[.42,.36],m:'kps'},lampu:{n:'Lampu lantai',h:20000,f:[.4,.4]},karpet:{n:'Karpet',h:15000,f:[1.5,1.5],rata:1},tanaman:{n:'Tanaman',h:10000,f:[.56,.56]},ukulele:{n:'Ukulele',h:15000,f:[.28,.2]},oyen:{n:'Oyen',h:0,f:[.24,.32],satu:1}};
const WR=['#2443e0','#ff5a3c','#ffc814','#ffb3c7','#f3efe6','#3fa564'];
// susunan contoh: [barang, sisi x (-1 kiri, 1 kanan, 0 tengah), jarak, sisi z (-1 belakang), jarak, putaran x90, warna]
const SUSUN=[
[['kasur',-1,.56,-1,1.04,0],['meja',1,.78,-1,.3,0],['kursi',1,.78,-1,.92,2],['lemari',-1,.3,1,.55,1],['karpet',0,-.35,0,-.35,0],['oyen',1,.55,1,.5,0],['kipas',0,.12,-1,.25,0]],
[['kasur',-1,1.04,-1,.56,1,1],['meja',-1,.3,1,.62,1],['kursi',-1,.88,1,.62,3,3],['lemari',1,.48,-1,.3,0,4],['karpet',0,-.3,0,-.3,0],['tanaman',1,.35,0,0,0],['lampu',-1,.25,0,.1,0],['oyen',0,-.3,0,-.2,0]],
[['kasur',1,.56,-1,1.04,0,3],['meja',-1,.62,-1,.3,0],['kursi',-1,.62,-1,.9,2,0],['rak',-1,.18,0,.05,1],['kursimalas',-1,.5,1,.5,1],['karpet',0,.1,1,.8,0],['ukulele',-1,.2,0,.72,1],['oyen',0,-.2,1,.6,3]],
[['kasur',-1,.56,-1,1.04,0,5],['kulkas',1,.32,-1,.32,0,1],['ricecooker',1,.95,-1,.24,0],['dispenser',1,1.45,-1,.22,0],['meja',-1,.3,1,.6,1],['kursi',-1,.86,1,.6,3,1],['oyen',1,.6,0,-.1,0]]];
let S={u:'b',d:0,isi:[]},T,scn,cam,ren,ruang,model={},obj=[],pil=null,seret=null,riw=[],kotor=false,az=.72,ti=.58,siap=false,gradasi;
const minta=()=>{if(!kotor&&siap){kotor=true;requestAnimationFrame(gbr)}},rest=()=>new Promise(r=>setTimeout(r,30));
const dariSusun=(n,u)=>SUSUN[n].map(([k,ax,ox,azz,oz,r,w])=>({k,x:+(ax?ax*(UK[u].w/2-ox):ox*-1).toFixed(2),z:+(azz?azz*(UK[u].d/2-oz):-oz).toFixed(2),r,...(w!=null?{w}:{})}));
const alas=o=>{const[a,b]=B[o.k].f;return o.r%2?[b,a]:[a,b]};
const jepit=o=>{const[a,b]=alas(o),{w,d}=UK[S.u];o.x=Math.min(w/2-a/2-.02,Math.max(-w/2+a/2+.02,o.x));o.z=Math.min(d/2-b/2-.02,Math.max(-d/2+b/2+.02,o.z));return o};
const tabrak=o=>{if(B[o.k].rata)return null;const[a,b]=alas(o);return S.isi.find(q=>{if(q===o||B[q.k].rata)return false;const[c,d]=alas(q);return Math.abs(o.x-q.x)<(a+c)/2-.05&&Math.abs(o.z-q.z)<(b+d)/2-.05})};
const simpan=()=>{try{localStorage.mykos_tata=JSON.stringify(S)}catch{}},ingat=()=>{riw.push(JSON.stringify(S));if(riw.length>40)riw.shift();$('#batal').disabled=false};
const kata=t=>{pesan.textContent=t;clearTimeout(kata.t);kata.t=setTimeout(()=>pesan.textContent='',3200)};
const harga=()=>{const sewa=S.isi.reduce((a,o)=>a+B[o.k].h,0),tot=UK[S.u].h+sewa;$('#rincian').innerHTML=[['Kamar '+UK[S.u].n,rp(UK[S.u].h)],['Sewa perabot tambahan',rp(sewa)]].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('');
 const el=$('#total'),dr=harga.v??tot,t0=performance.now();harga.v=tot;const jl=n=>{const u=diam?1:Math.min(1,(n-t0)/380);el.textContent=rp(dr+(tot-dr)*(1-(1-u)**3));if(u<1&&harga.v===tot)requestAnimationFrame(jl)};jl(t0)};
const teks=()=>{const c={};for(const o of S.isi)if(o.k!=='oyen')c[o.k]=(c[o.k]||0)+1;return`Ukuran yang saya cari ${UK[S.u].n}, dengan ${Object.entries(c).map(([k,n])=>(n>1?n+' ':'')+B[k].n.toLowerCase()).join(', ')}. Hitungannya ${rp(harga.v)} sebulan.`};
const tombol=()=>{$('#ukuran').innerHTML=Object.entries(UK).map(([k,v])=>`<button class="pil" data-u="${k}" aria-pressed="${k===S.u}">${v.n}</button>`).join('');$('#dinding').innerHTML=DND.map(([n,c],i)=>`<button class="warna" style="--w:${c}" data-d="${i}" aria-label="Dinding ${n.toLowerCase()}" aria-pressed="${i===S.d}"></button>`).join('')};
const geo=(w,h,d)=>new T.BoxGeometry(w,h,d);
const bangun=()=>{if(ruang){scn.remove(ruang);ruang.traverse(m=>m.geometry?.dispose())}ruang=new T.Group;const{w,d}=UK[S.u],h=2.5,t=.12,wm=new T.MeshStandardMaterial({color:DND[S.d][1],roughness:.95}),pu=new T.MeshStandardMaterial({color:'#fffaf5',roughness:.7}),add=(g,m,x,y,z,sh=1)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.receiveShadow=true;q.castShadow=!!sh;ruang.add(q);return q};
 add(geo(w+t,.14,d+t),pu,-t/2,-.085,-t/2);const fl=add(new T.PlaneGeometry(w,d),new T.MeshStandardMaterial({map:lantai(w,d),roughness:.62}),0,0,0,0);fl.rotation.x=-Math.PI/2;
 // dinding belakang dengan jendela
 const jx=w*.12,jw=1.15,j0=.95,j1=2.05,zb=-d/2-t/2;add(geo(w/2+jx-jw/2+t,h,t),wm,(-w/2+jx-jw/2-t)/2,h/2,zb);add(geo(w/2-jx-jw/2,h,t),wm,(w/2+jx+jw/2)/2,h/2,zb);add(geo(jw,j0,t),wm,jx,j0/2,zb);add(geo(jw,h-j1,t),wm,jx,(h+j1)/2,zb);
 const lg=add(new T.PlaneGeometry(jw,j1-j0),new T.MeshBasicMaterial({map:gradasi}),jx,(j0+j1)/2,-d/2-.09,0);lg.receiveShadow=false;for(const[a,b,x,y]of[[jw+.1,.05,jx,j0],[jw+.1,.05,jx,j1],[.05,j1-j0,jx-jw/2,(j0+j1)/2],[.05,j1-j0,jx+jw/2,(j0+j1)/2],[.035,j1-j0,jx,(j0+j1)/2]])add(geo(a,b,.09),pu,x,y,-d/2-.02);
 add(geo(t,h,d),wm,-w/2-t/2,h/2,0);for(const g of[[geo(w,.08,.02),0,.04,-d/2+.01],[geo(.02,.08,d),-w/2+.01,.04,0]])add(g[0],pu,g[1],g[2],g[3],0);
 const ps=(n,x,y,z,r,s=.5)=>{const p=add(new T.PlaneGeometry(s,s*1.43),new T.MeshStandardMaterial({map:poster[n],roughness:.8}),x,y,z,0);p.rotation.y=r};ps(2,-w/2+.012,1.7,-d*.04,Math.PI/2);ps(3,-w/2+.012,1.7,-d*.27,Math.PI/2);ps(1,-w/2+w*.16,1.66,-d/2+.012,0,.46);
 scn.add(ruang)};
const lantai=(w,d)=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),R=(i=>()=>(i=(i*16807)%2147483647)/2147483647)(9);for(let r=0;r<8;r++)for(let k=-1;k<3;k++){const l=30+R()*7;x.fillStyle=`hsl(${25+R()*4} ${42+R()*8}% ${l+14}%)`;x.fillRect(k*256+(r%2)*128,r*64,255,63);for(let q=0;q<9;q++){x.fillStyle=`hsla(22,50%,${20+R()*20}%,.10)`;x.fillRect(k*256+(r%2)*128,r*64+R()*62,255,1+R()*2)}}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(w/1.5,d/1.5);t.anisotropy=8;return t};
const poster={};
const pasang=o=>{const g=model[o.k].clone(true);if(o.w!=null&&B[o.k].m)g.traverse(m=>{if(m.isMesh&&m.material.name.startsWith(B[o.k].m)){m.material=m.material.clone();m.material.color.set(WR[o.w])}});g.userData.o=o;g.traverse(m=>{if(m.isMesh)m.userData.g=g});scn.add(g);const it={o,g,y:diam?0:.5};obj.push(it);letak(it);return it};
const letak=it=>{it.g.position.set(it.o.x,Math.max(0,it.y),it.o.z);it.g.rotation.y=it.o.r*Math.PI/2};
const ulang=()=>{for(const i of obj)scn.remove(i.g);obj=[];pilihB(null);S.isi.forEach(jepit);bangun();S.isi.forEach((o,i)=>{const it=pasang(o);if(!diam)it.y=.25+i*.07});tombol();harga();simpan();rak();minta()};
const pilihB=it=>{pil=it;alat.hidden=!it;cincin.visible=!!it;if(it){$('#warna').hidden=!B[it.o.k].m;$('#buang').hidden=false}minta()};
let cincin;
const rak=()=>{for(const b of $('#rakbarang').children)if(B[b.dataset.k]?.satu)b.hidden=S.isi.some(o=>o.k===b.dataset.k)};
const tambah=k=>{if(S.isi.length>=22){kata('Kamarnya sudah penuh. Buang satu dulu.');return}const{w,d}=UK[S.u],o={k,x:0,z:0,r:0};S.isi.push(o);let ok=false;cari:for(const r of[0,1])for(let z=-d/2;z<=d/2;z+=.15)for(let x=-w/2;x<=w/2;x+=.15){Object.assign(o,{x,z,r});jepit(o);if(!tabrak(o)){ok=true;break cari}}
 S.isi.pop();if(!ok){kata(`${B[k].n} tidak muat. Geser atau buang yang lain dulu.`);return}ingat();o.x=+o.x.toFixed(2);o.z=+o.z.toFixed(2);S.isi.push(o);pilihB(pasang(o));harga();simpan();rak();KOS.suara?.klik()};
const putar=()=>{if(!pil)return;const a={...pil.o};for(let i=1;i<4;i++){Object.assign(pil.o,a,{r:(a.r+i)%4});jepit(pil.o);if(!tabrak(pil.o)){const b={...pil.o};Object.assign(pil.o,a);ingat();Object.assign(pil.o,b);letak(pil);simpan();minta();return}}Object.assign(pil.o,a);kata('Tidak cukup ruang untuk memutar.')};
const buang=()=>{if(!pil)return;ingat();S.isi.splice(S.isi.indexOf(pil.o),1);scn.remove(pil.g);obj.splice(obj.indexOf(pil),1);pilihB(null);harga();simpan();rak();minta()};
const ukur=()=>{const w=papan.clientWidth,h=papan.clientHeight;ren.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();minta()};
let then=0;
const gbr=now=>{kotor=false;const dt=Math.min(.05,(now-then)/1000||.016);then=now;let lagi=false;
 for(const it of obj){const tj=seret?.it===it&&seret.jalan?.07:0;if(Math.abs(it.y-tj)>.001){it.y+=(tj-it.y)*(1-Math.exp(-dt*11));lagi=true}else it.y=tj;letak(it);if(it.o.k==='kipas'&&!diam&&terlihat){it.b??=it.g.getObjectByName('kipas_baling');if(it.b)it.b.rotation.z-=dt*13;lagi=true}if(it.lompat>0){it.lompat-=dt;it.g.position.y=Math.abs(Math.sin(it.lompat*9))*.22;lagi=true}}
 const{w,d}=UK[S.u],as=cam.aspect,jr=(as<1.25?1.02+(1.25-as)*1.25:1.02)*(w+d+2.1)*1.12;cam.position.set(Math.sin(az)*Math.cos(ti)*jr,Math.sin(ti)*jr+.55,Math.cos(az)*Math.cos(ti)*jr);cam.lookAt(-.1,.82,-.1);
 if(pil){const[a,b]=alas(pil.o),t=!!tabrak(pil.o);cincin.scale.set(a+.12,1,b+.12);cincin.position.set(pil.o.x,.012,pil.o.z);cincin.material.color.set(t?'#ff2a1a':'#2443e0');const p=new T.Vector3(pil.o.x,pil.tg??=new T.Box3().setFromObject(pil.g).max.y+.12,pil.o.z).project(cam),W=papan.clientWidth,H=papan.clientHeight,aw=alat.offsetWidth;alat.style.transform=`translate(${Math.min(W-aw-8,Math.max(8,(p.x+1)/2*W-aw/2))}px,${Math.min(H-60,Math.max(66,(1-p.y)/2*H-54))}px)`;alat.style.opacity=seret?.jalan?.25:1}
 ren.render(scn,cam);if(lagi)minta()};
let terlihat=false;
let mulaiSudah=false;
const mulai=async()=>{if(mulaiSudah)return;mulaiSudah=true;try{
 T=await import('./vendor/three.module.min.js');const[{GLTFLoader},{RoomEnvironment},{default:b64}]=await Promise.all([import('./vendor/GLTFLoader.js'),import('./vendor/RoomEnvironment.js'),import('./tata/perabot.js')]);
 ren=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:false});ren.setPixelRatio(Math.min(devicePixelRatio,2));ren.toneMapping=T.NeutralToneMapping??T.ACESFilmicToneMapping;ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;await rest();
 scn=new T.Scene;scn.environment=new T.PMREMGenerator(ren).fromScene(new RoomEnvironment,.04).texture;scn.environmentIntensity=.42;const sun=new T.DirectionalLight('#fff0d8',2.6);sun.position.set(3.2,6,4);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0004;sun.shadow.normalBias=.02;Object.assign(sun.shadow.camera,{left:-4,right:4,top:4,bottom:-4,near:.5,far:16});scn.add(sun,new T.HemisphereLight('#ffffff','#ffd9a0',.75));
 const tn=new T.Mesh(new T.PlaneGeometry(40,40),new T.ShadowMaterial({opacity:.2,color:'#7a4a00'}));tn.rotation.x=-Math.PI/2;tn.position.y=-.156;tn.receiveShadow=true;scn.add(tn);
 cam=new T.PerspectiveCamera(30,1,.1,60);await rest();const s=atob(b64),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);await rest();const g=await new GLTFLoader().parseAsync(u.buffer,'');
 for(const n of[...g.scene.children]){const k=n.name;if(!B[k])continue;n.position.set(0,0,0);n.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;if(m.material.map)m.material.map.anisotropy=4;if(m.material.transparent)m.castShadow=false;if(k==='tanaman')m.material.side=T.DoubleSide}});model[k]=n}
 // belang Oyen
 model.oyen.traverse(m=>{if(!m.isMesh)return;const p=m.geometry.attributes.position,c=new Float32Array(p.count*3),a=new T.Color('#c05a0c'),b=new T.Color('#f79433');for(let i=0;i<p.count;i++){const q=Math.sin(p.getY(i)*78+Math.sin(p.getX(i)*30)*1.3+Math.sin(p.getZ(i)*22))>.35?a:b;c.set([q.r,q.g,q.b],i*3)}m.geometry.setAttribute('color',new T.BufferAttribute(c,3));m.material=new T.MeshStandardMaterial({vertexColors:true,roughness:.9})});
 const lt=new T.TextureLoader;await Promise.all([1,2,3].map(async i=>{poster[i]=await lt.loadAsync(`tata/poster${i}.webp`);poster[i].colorSpace=T.SRGBColorSpace;poster[i].anisotropy=8}));
 {const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d'),q=x.createLinearGradient(0,0,0,128);q.addColorStop(0,'#5aa7ff');q.addColorStop(1,'#d5ecff');x.fillStyle=q;x.fillRect(0,0,64,128);x.fillStyle='#ffffffcc';for(const[a,b,r]of[[14,46,8],[24,42,11],[36,47,8],[46,84,7],[54,80,9]]){x.beginPath();x.arc(a,b,r,0,7);x.fill()}gradasi=new T.CanvasTexture(c);gradasi.colorSpace=T.SRGBColorSpace}
 cincin=new T.Mesh((()=>{const a=new T.Shape([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]].map(p=>new T.Vector2(...p)));const f=.47;a.holes.push(new T.Path([[-f,-f],[-f,f],[f,f],[f,-f]].map(p=>new T.Vector2(...p))));return new T.ShapeGeometry(a).rotateX(-Math.PI/2)})(),new T.MeshBasicMaterial({color:'#2443e0',transparent:true,opacity:.9,depthWrite:false}));cincin.renderOrder=3;cincin.visible=false;scn.add(cincin);
 // gambar kecil tiap perabot
 const tc=new T.PerspectiveCamera(26,1,.1,30),bx=new T.Box3,ps=new T.Vector3,pu=new T.Vector3;tn.visible=false;ren.setPixelRatio(1);ren.setSize(176,176,false);const html=[];
 for(const k in B){const m=model[k];scn.add(m);bx.setFromObject(m);bx.getCenter(ps);const r=bx.getSize(pu).length()/2,dd=r/Math.sin(13*Math.PI/180)*.92;tc.position.set(ps.x+dd*.52,ps.y+dd*.42,ps.z+dd*.74);tc.lookAt(ps);ren.render(scn,tc);html.push([k,ren.domElement.toDataURL('image/png')]);scn.remove(m);await rest()}
 $('#rakbarang').innerHTML=html.map(([k,i])=>`<button type="button" data-k="${k}"><img src="${i}" alt="">${B[k].n}<small>${B[k].h?'+'+rp(B[k].h).slice(3):k==='oyen'?'gratis':'termasuk'}</small></button>`).join('');tn.visible=true;ren.setPixelRatio(Math.min(devicePixelRatio,2));
 try{const q=JSON.parse(localStorage.mykos_tata);if(UK[q.u]&&DND[q.d]&&Array.isArray(q.isi)&&q.isi.every(o=>B[o.k]&&isFinite(o.x)&&isFinite(o.z)))S=q}catch{}
 if(!S.isi.length)S.isi=dariSusun(0,S.u);
 $('#tunggu').remove();papan.prepend(ren.domElement);ren.domElement.tabIndex=0;ren.domElement.setAttribute('role','application');ren.domElement.setAttribute('aria-label','Kamar 3D. Enter memilih perabot, panah menggeser, R memutar, Delete membuang.');siap=true;ulang();const ro=new ResizeObserver(ukur);ro.observe(papan);ukur();kendali(ren.domElement);KOS.tata={S:()=>S,obj:()=>obj,cam:()=>cam,T};$('#batal').disabled=true;
 setTimeout(()=>{const g=ren.getContext();ren.render(scn,cam);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(4))},900);
 new IntersectionObserver(v=>{terlihat=v[0].isIntersecting;if(terlihat)minta()}).observe(papan)}catch(e){console.error(e);const w=$('#tunggu');if(w)w.textContent='Kamar 3D tidak bisa dibuka di perangkat ini.'}};
const kendali=c=>{const rc=new T.Raycaster,v=new T.Vector2,pl=new T.Plane(new T.Vector3(0,1,0),0),h=new T.Vector3;
 const sinar=e=>{const r=c.getBoundingClientRect();v.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2);rc.setFromCamera(v,cam)},kena=e=>{sinar(e);const q=rc.intersectObjects(obj.map(i=>i.g),true)[0];return q&&{it:obj.find(i=>i.g===q.object.userData.g),y:q.point.y,p:q.point}};
 c.addEventListener('touchstart',e=>{if(e.touches.length===1&&kena(e.touches[0]))e.preventDefault()},{passive:false});
 c.addEventListener('pointerdown',e=>{const k=kena(e);c.setPointerCapture(e.pointerId);if(k){pilihB(k.it);seret={it:k.it,y:k.y,dx:k.it.o.x-k.p.x,dz:k.it.o.z-k.p.z,awal:{...k.it.o},sah:{...k.it.o},snap:JSON.stringify(S),x0:e.clientX,y0:e.clientY}}else seret={orb:1,x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY}});
 c.addEventListener('pointermove',e=>{if(!seret){if(e.pointerType==='mouse')c.style.cursor=kena(e)?'grab':'';return}
  if(!seret.jalan&&Math.hypot(e.clientX-seret.x0,e.clientY-seret.y0)<5)return;seret.jalan=true;
  if(seret.orb){az=Math.min(1.45,Math.max(.12,az-(e.clientX-seret.x)*.006));if(e.pointerType==='mouse')ti=Math.min(1.25,Math.max(.28,ti+(e.clientY-seret.y)*.004));seret.x=e.clientX;seret.y=e.clientY;minta();return}
  c.style.cursor='grabbing';sinar(e);pl.constant=-seret.y;if(!rc.ray.intersectPlane(pl,h))return;const o=seret.it.o;o.x=Math.round((h.x+seret.dx)*20)/20;o.z=Math.round((h.z+seret.dz)*20)/20;jepit(o);if(!tabrak(o))seret.sah={...o};minta()});
 const lepas=()=>{if(!seret)return;const s=seret;seret=null;c.style.cursor='';if(s.orb){if(!s.jalan)pilihB(null);return}
  const o=s.it.o,t=tabrak(o);if(t){kata(`Mentok ${B[t.k].n.toLowerCase()}.`);Object.assign(o,s.sah)}if(s.jalan&&(o.x!==s.awal.x||o.z!==s.awal.z)){riw.push(s.snap);$('#batal').disabled=false}
  if(!s.jalan&&o.k==='oyen'){s.it.lompat=.7;const p=s.it.g.position.clone().setY(.45).project(cam);KOS.gelembung((p.x+1)/2*papan.clientWidth,(1-p.y)/2*papan.clientHeight-40,'Meong',papan);KOS.oyen('tata')}simpan();minta()};
 c.addEventListener('pointerup',lepas);c.addEventListener('pointercancel',lepas);
 c.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();pilihB(obj[(obj.indexOf(pil)+1)%obj.length]);kata(`${B[pil.o.k].n} dipilih.`);if(pil.o.k==='oyen')KOS.oyen('tata');return}if(!pil)return;const g={ArrowLeft:[-.1,0],ArrowRight:[.1,0],ArrowUp:[0,-.1],ArrowDown:[0,.1]}[e.key];if(g){e.preventDefault();const a={...pil.o};ingat();pil.o.x+=g[0];pil.o.z+=g[1];jepit(pil.o);const t=tabrak(pil.o);if(t){Object.assign(pil.o,a);riw.pop();kata(`Mentok ${B[t.k].n.toLowerCase()}.`)}simpan();minta()}else if(e.key.toLowerCase()==='r')putar();else if(e.key==='Delete'||e.key==='Backspace'){e.preventDefault();buang()}else if(e.key==='Escape')pilihB(null)})};
$('#putar').addEventListener('click',putar);$('#buang').addEventListener('click',buang);
$('#warna').addEventListener('click',()=>{if(!pil)return;ingat();const o=pil.o;o.w=((o.w??-1)+1)%WR.length;scn.remove(pil.g);obj.splice(obj.indexOf(pil),1);const it=pasang(o);it.y=0;pilihB(it);simpan()});
$('#batal').addEventListener('click',()=>{const q=riw.pop();if(q){S=JSON.parse(q);ulang()}$('#batal').disabled=!riw.length});
let ac=0;$('#acak').addEventListener('click',()=>{if(!siap)return;ingat();ac=(ac+1)%SUSUN.length;S.isi=dariSusun(ac,S.u);S.d=(S.d+1+Math.floor(Math.random()*3))%DND.length;ulang()});
$('#ukuran').addEventListener('click',e=>{const u=e.target.dataset.u;if(!u||!siap||u===S.u)return;ingat();S.u=u;S.isi.forEach(jepit);const sisa=[];for(const o of[...S.isi]){if(tabrak(o)){S.isi.splice(S.isi.indexOf(o),1);sisa.push(o)}}ulang();for(const o of sisa){const n=S.isi.length;tambah(o.k);if(S.isi.length>n){riw.pop()}else kata(`${B[o.k].n} tidak muat di ukuran ini, jadi dikeluarkan.`)}pilihB(null)});
$('#dinding').addEventListener('click',e=>{const d=e.target.dataset.d;if(d==null||!siap)return;ingat();S.d=+d;bangun();tombol();simpan();minta()});
$('#rakbarang').addEventListener('click',e=>{const k=e.target.closest('button')?.dataset.k;if(k)tambah(k)});
$('#pakai').addEventListener('click',()=>{if(siap)KOS.setTataan(teks())});
tombol();harga();
const io=new IntersectionObserver(v=>{if(v[0].isIntersecting){io.disconnect();mulai()}},{rootMargin:'400px'});io.observe(papan);
// disiapkan lebih awal, tapi hanya saat pengunjung sedang diam supaya gulirnya tidak tersendat
let gulir=0;addEventListener('scroll',()=>gulir=performance.now(),{passive:true});
addEventListener('film-siap',()=>{const j=setInterval(()=>{if(mulaiSudah)return clearInterval(j);if(performance.now()-gulir<1400)return;clearInterval(j);io.disconnect();mulai()},500)},{once:true});
