// Pilih kamar, gerbang, survei, Oyen, dan navigasi
{
const{$,cl,ss}=KOS,rp=n=>'Rp '+Math.round(n).toLocaleString('id-ID'),el=(t,o={})=>Object.assign(document.createElement(t),o);KOS.rp=rp;
// ---- navigasi: #lampu ada di ujung film
const keLampu=()=>{const f=$('.film');scrollTo({top:KOS.diam?$('#kamar').getBoundingClientRect().top+scrollY:f.offsetTop+(f.offsetHeight-innerHeight)*.93,behavior:'instant'})};
document.addEventListener('click',e=>{const a=e.target.closest('a[href="#lampu"]');if(a){e.preventDefault();keLampu();history.replaceState(null,'','#lampu')}});
if(location.hash==='#lampu')addEventListener('load',()=>setTimeout(keLampu,50));
// kepala mengikuti warna bagian yang sedang lewat supaya tidak menimpa isi
const bagian=[...document.querySelectorAll('main>section:not(.film),footer')].map(g=>[g,getComputedStyle(g).backgroundColor,['pilih','survei'].includes(g.id)||g.tagName==='FOOTER']);let bgn=null;
KOS.warnaKepala=()=>{const b=bagian.find(([g])=>{const r=g.getBoundingClientRect();return r.top<=34&&r.bottom>34});const k=$('#kepala');if(b===bgn&&k.style.background)return;bgn=b;if(!b)return;k.style.background=b[1]==='rgba(0, 0, 0, 0)'?'var(--putih)':b[1];k.classList.toggle('malam',b[2])};
if(KOS.diam)addEventListener('scroll',KOS.warnaKepala,{passive:true});
// ---- pilih kamar
const K={
101:{n:'Kamar 101',isi:0,h:1150000,u:'3 × 3,5 m',t:'Penghuninya merawat banyak tanaman di dalam kamar.',d:[['Hadap','Halaman belakang'],['Isi','Kasur, meja, rak dinding']]},
201:{n:'Kamar 201',isi:1,nanti:1,h:1150000,u:'3 × 3,5 m',t:'Dekat tangga. Kipas berdiri sudah ada di dalam.',d:[['Hadap','Kota, sisi timur'],['Isi','Kasur, meja samping, kipas']]},
202:{n:'Kamar 202',isi:0,h:1250000,u:'3 × 3,5 m',t:'Ini kamar yang lampunya tadi kamu mainkan.',d:[['Hadap','Kota, tengah'],['Isi','Kasur, meja, lemari, lampu tumblr']]},
203:{n:'Kamar 203',isi:0,h:1200000,u:'3 × 3,5 m',t:'Empat rak buku, semuanya penuh.',d:[['Hadap','Kota, sisi barat'],['Isi','Kasur, meja, kursi santai']]},
301:{n:'Kamar 301',isi:0,h:1200000,u:'3 × 3,5 m',t:'Penghuninya kerja malam, jadi mejanya pakai monitor besar.',d:[['Hadap','Kota, sisi timur'],['Isi','Kasur, meja lebar, karpet']]},
302:{n:'Kamar 302',isi:1,h:950000,u:'3 × 3,5 m',t:'Paling murah karena perabotnya baru kasur.',d:[['Hadap','Kota, paling tinggi'],['Isi','Kasur']]},
303:{n:'Kamar 303',isi:1,nanti:1,h:1250000,u:'3 × 3,5 m',t:'Ada lemari laci dan gantungan baju tambahan.',d:[['Hadap','Kota, sisi barat'],['Isi','Kasur, lemari laci, gantungan']]}};
const G=$('#gedung');
const buka=(n,nyala=true)=>{const k=K[n];$('#r-foto').src=`foto/k${n}.webp`;$('#r-foto').alt=`Isi ${k.n}`;$('#r-nama').textContent=k.n;$('#r-teks').textContent=k.t;const s=$('#r-status');s.textContent=k.nanti?'Kosong bulan depan':k.isi?'Kosong, siap huni':'Sudah ada penghuninya';s.classList.toggle('ada',!!k.isi);
 $('#r-daftar').replaceChildren(...[['Ukuran',k.u],...k.d].map(([a,b])=>{const l=el('li');l.append(el('span',{textContent:a}),el('span',{textContent:b}));return l}));
 $('#r-harga').replaceChildren(rp(k.h),el('small',{textContent:' sebulan'}));const a=$('#r-aksi');a.textContent=k.isi?`Survei ${k.n.toLowerCase()}`:'Lihat yang masih kosong';a.href=k.isi?'#survei':'#pilih';a.dataset.n=k.isi?n:'';
 document.querySelectorAll('.pintu').forEach(p=>p.setAttribute('aria-pressed',p.dataset.n===String(n)));document.querySelectorAll('.nyala').forEach(p=>p.classList.toggle('on',nyala&&p.dataset.n===String(n)))};
fetch('foto/pilih.json').then(r=>r.json()).then(J=>{
 for(const n of Object.keys(K)){const[x0,y0,x1,y1]=J[n],k=K[n];
  if(k.isi){const d=el('div',{className:'nyala'}),cx=(x0+x1)/2*100,cy=(y0+y1)/2*100,rx=(x1-x0)*66,ry=(y1-y0)*74,m=`radial-gradient(${rx}% ${ry}% at ${cx}% ${cy}%,#000 62%,#0000)`;d.dataset.n=n;d.style.webkitMaskImage=d.style.maskImage=m;G.append(d)}
  const b=el('button',{className:'pintu'+(k.isi?' kosong':'')});b.dataset.n=n;b.setAttribute('aria-label',`${k.n}, ${k.nanti?'kosong bulan depan':k.isi?'kosong':'terisi'}`);b.style.cssText=`left:${x0*100}%;top:${y0*100}%;width:${(x1-x0)*100}%;height:${(y1-y0)*100}%`;const lb=el('span',{textContent:n});if(k.isi)lb.append(el('i',{textContent:k.nanti?' bulan depan':' kosong'}));b.append(lb);b.addEventListener('click',()=>{buka(n);KOS.suara?.klik()});
  if(k.isi){const d=G.querySelector(`.nyala[data-n="${n}"]`);b.addEventListener('pointerenter',()=>d.classList.add('on'));b.addEventListener('pointerleave',()=>{if(b.getAttribute('aria-pressed')!=='true')d.classList.remove('on')})}G.append(b)}
 const[cx,cy]=J.kucing,o=el('button',{className:'oy'});o.setAttribute('aria-label','Kucing oren di halaman');o.style.cssText=`position:absolute;z-index:3;left:${cx*100}%;top:${cy*100}%;width:48px;height:48px;margin:-30px 0 0 -24px`;o.addEventListener('click',()=>{KOS.gelembung(o.offsetLeft+20,o.offsetTop-30,'Meong',G);oyen('halaman')});G.append(o);buka(302)}).catch(()=>buka(302));
$('#r-aksi').addEventListener('click',e=>{const n=e.currentTarget.dataset.n;if(n){$('#kamar-p').value=n;susun()}else{e.preventDefault();buka(302);G.scrollIntoView({block:'center',behavior:KOS.diam?'auto':'smooth'})}});
// ---- gerbang: empat foto render yang bergantian menurut jam
const P=$('#pulang'),GG=[...document.querySelectorAll('#gambar-gerbang img')];
const JAWAB=[[21,'Gerbang masih terbuka','Tamu juga masih boleh main di ruang bersama.'],[22,'Gerbang masih terbuka','Jam tamu sudah habis. Penghuni bebas masuk.'],[23,'Sebentar lagi ditutup','Gerbang ditutup pukul 23.00.'],[26,'Tempel kartu di tiang kanan','Tidak ada jam malam. Kartu kamarmu juga membuka gerbang.'],[28.4,'Tempel kartu, masuk pelan-pelan','Penghuni lain sudah tidur. Lampu tangga menyala otomatis.'],[29,'Tempel kartu di tiang kanan','Gerbang dibuka lagi pukul 05.00.'],[31,'Gerbang sudah terbuka','Dibuka setiap hari pukul 05.00.']];
const gerbang=()=>{const j=+P.value,k=j<19.5?'senja':j<23?'malam':j<29?'tutup':'pagi';for(const g of GG)g.style.opacity=+(g.dataset.g===k);
 const[,t,p]=JAWAB.find(q=>j<q[0]);const jj=j%24,js=`${String(Math.floor(jj)).padStart(2,'0')}.${jj%1?'30':'00'}`;$('#pulang-j').textContent=`${js}. ${t}`;$('#pulang-t').textContent=p;P.setAttribute('aria-valuetext',js)};
P.addEventListener('input',gerbang);gerbang();addEventListener('pageshow',()=>setTimeout(gerbang));
// ---- survei
const sel=$('#kamar-p');sel.append(...Object.keys(K).filter(n=>K[n].isi).map(n=>el('option',{value:n,textContent:`${K[n].n}, ${rp(K[n].h)}${K[n].nanti?', bulan depan':''}`})),el('option',{value:'bebas',textContent:'Belum tahu, mau lihat semua'}));sel.value='302';
const JAM=['09.00','11.00','14.00','16.30','19.00'];let jam='16.30';$('#jam-s').replaceChildren(...JAM.map(j=>{const b=el('button',{type:'button',className:'pil',textContent:j});b.addEventListener('click',()=>{jam=j;susun()});return b}));
const iso=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`,bsk=new Date;$('#tanggal').min=iso(bsk);bsk.setDate(bsk.getDate()+1);$('#tanggal').value=iso(bsk);
let tataan='';KOS.setTataan=t=>{tataan=t;susun()};
const susun=()=>{const n=$('#nama').value.trim(),k=sel.value,t=$('#tanggal').value,[y,m,d]=t.split('-').map(Number),h=t?new Date(y,m-1,d).toLocaleDateString('id-ID',{weekday:'long',day:'numeric',month:'long'}):'(tanggal menyusul)';
 const p=`Halo My Kos${n?`, saya ${n}`:''}. Saya mau survei ${k==='bebas'?'kamar yang masih kosong':`kamar ${k}`} hari ${h} pukul ${jam}.${tataan?`\n\n${tataan}`:''}\n\nMasih bisa di jam itu?`;$('#pesan').textContent=p;$('#wa').href='https://wa.me/?text='+encodeURIComponent(p);[...$('#jam-s').children].forEach(b=>b.setAttribute('aria-pressed',b.textContent===jam));return p};
$('#form').addEventListener('input',susun);$('#form').addEventListener('submit',e=>e.preventDefault());addEventListener('pageshow',()=>setTimeout(susun));susun();
$('#salin').addEventListener('click',async()=>{const p=susun(),k=$('#kabar');try{await navigator.clipboard.writeText(p);k.textContent='Pesan sudah disalin. Tinggal tempel ke chat pengelola.'}catch{const r=document.createRange();r.selectNodeContents($('#pesan'));const s=getSelection();s.removeAllRanges();s.addRange(r);k.textContent='Pesannya sudah disorot, tinggal kamu salin.'}});
// ---- cari Oyen
const SVG='<img src="foto/oyen-potong.webp" alt="" width="560" height="672" loading="lazy">',ketemu=new Set;try{for(const o of JSON.parse(localStorage.mykos_oyen||'[]'))ketemu.add(o)}catch{}
const hit=$('#hitung'),tulis=()=>{hit.innerHTML=SVG;hit.append(el('span',{textContent:`Oyen ${ketemu.size} dari 5`}));};tulis();let hT;const muncul=()=>{hit.classList.add('on');clearTimeout(hT);hT=setTimeout(()=>hit.classList.remove('on'),3600)};
const oyen=KOS.oyen=k=>{if(ketemu.has(k))return;ketemu.add(k);try{localStorage.mykos_oyen=JSON.stringify([...ketemu])}catch{}tulis();muncul();if(ketemu.size===5)setTimeout(()=>{const d=$('#menang');d.showModal?.()},900)};
$('#tutup').addEventListener('click',()=>$('#menang').close());
const taruh=(ibu,css,k,kata)=>{const b=el('button',{className:'oyen',innerHTML:SVG});b.setAttribute('aria-label','Kucing oren');b.style.cssText=css;b.addEventListener('click',()=>{b.classList.remove('ketemu');void b.offsetWidth;b.classList.add('ketemu');KOS.gelembung(b.offsetLeft+20,b.offsetTop-34,kata,ibu);oyen(k)});ibu.append(b)};
taruh($('footer'),'','bawah','Meong');
// Oyen di gerbang pada gambar pertama film
if(!KOS.diam){const l=$('.layar'),b=el('button',{className:'oy'});b.setAttribute('aria-label','Kucing oren di gerbang');b.style.cssText='position:absolute;left:0;top:0;width:54px;height:54px;z-index:3;border-radius:50%';b.addEventListener('click',()=>{const r=b.getBoundingClientRect(),w=l.getBoundingClientRect();KOS.gelembung(r.left-w.left+24,r.top-w.top-26,'Meong',l);oyen('gerbang')});l.append(b);
 KOS.kucingFilm=(p,x,y,w,h)=>{b.style.display=p?'':'none';if(p)b.style.transform=`translate(${x+w*p[0]-27}px,${y+h*(p[1]-p[2]*.5)-27}px)`}}
}
