const $=i=>document.getElementById(i),RM=matchMedia("(prefers-reduced-motion:reduce)").matches,TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
/* canvas o'lchami: ekranga mos tiniqlikda */
const fit=c=>{const d=Math.min(devicePixelRatio||1,2),w=c.clientWidth,h=c.clientHeight;if(c.width!==Math.round(w*d)||c.height!==Math.round(h*d)){c.width=Math.round(w*d);c.height=Math.round(h*d)}const x=c.getContext("2d");x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,w,h);return[x,w,h]};
/* tovush to'lqini shakli */
const wave=i=>{const s=Math.sin(i*12.9898)*43758.5453,n=s-Math.floor(s);return .16+.84*Math.abs(Math.sin(i*.21)*.55+Math.sin(i*.063+1)*.45)*(.45+.55*n)};

/* ---------- 1. Diafragma ---------- */
const iris=$("iris"),NB=9;
function drawIris(o){
  const[x,w]=fit(iris),R=w/2+1,r=o*R*1.03;
  if(r>=R*1.02)return;
  x.save();x.translate(R-1,R-1);x.beginPath();x.arc(0,0,R,0,TAU);x.clip();
  const rot=o*1.05,a=TAU/NB,vr=r/Math.cos(a/2);
  const V=i=>[Math.cos(i*a+rot)*vr,Math.sin(i*a+rot)*vr];
  const B=i=>{const p=V(i),q=V(i+1),dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy)||1;let ux=dx/l,uy=dy/l;if(r<.5){const t=i*a+rot+a/2+Math.PI/2;ux=Math.cos(t);uy=Math.sin(t)}const b=q[0]*ux+q[1]*uy,c=vr*vr-R*R*1.1,t=-b+Math.sqrt(Math.max(0,b*b-c));return[q[0]+ux*t,q[1]+uy*t]};
  for(let i=0;i<NB;i++){
    const p=V(i),q=V(i+1),e=B(i),s=B(i-1),m=i*a+rot+a/2,mx=Math.cos(m),my=Math.sin(m);
    x.beginPath();x.moveTo(...p);x.lineTo(...q);x.lineTo(...e);const a0=Math.atan2(e[1],e[0]),a1=Math.atan2(s[1],s[0]);x.arc(0,0,R*1.05,a0,a1,true);x.closePath();
    const L=.5+.5*Math.cos(m-4.2),g=x.createLinearGradient(mx*r,my*r,mx*R,my*R),k=v=>`rgb(${v},${v},${v+3})`;
    g.addColorStop(0,k(Math.round(34+44*L)));g.addColorStop(.35,k(Math.round(24+24*L)));g.addColorStop(1,k(Math.round(12+10*L)));
    x.fillStyle=g;x.fill();
    x.beginPath();x.moveTo(...p);x.lineTo(...e);x.strokeStyle="rgba(0,0,0,.75)";x.lineWidth=3;x.stroke();
    x.beginPath();x.moveTo(...p);x.lineTo(...e);x.strokeStyle=`rgba(255,255,255,${.14+.3*L})`;x.lineWidth=1;x.stroke();
  }
  x.restore();
}
/* ---------- linzaga kirayotgan ovoz, chiqayotgan montaj ---------- */
const sig=$("sig"),stage=$("stage");let rv=1;
function drawSig(t){
  const[x,w,h]=fit(sig),cx=w/2,cy=h/2,D=h/2;
  for(let i=0,p=cx-D-26;p>-6;i++,p-=9){const f=1-i*9/(cx-D+1),b=(wave(i)*(.72+.28*Math.sin(t*2.1-i*.55)))*h*.27*Math.pow(cl(f),.55)*rv;x.fillStyle=`rgba(29,29,31,${.05+.3*f*f})`;x.beginPath();x.roundRect(p-2,cy-b/2,4,Math.max(4,b),2);x.fill()}
  const W=[74,128,52,96,150,64,110,84],H=h*.085;let p=cx+D+22,i=0;
  while(p<w+10){const q=W[i%8],f=1-(p-cx-D)/(cx-D+1);x.fillStyle=i==1?"#0071e3":`rgba(29,29,31,${.07+.16*cl(f)})`;x.beginPath();x.roundRect(p,cy-H-3,q,H,9);x.fill();const q2=W[(i+3)%8];x.fillStyle=`rgba(29,29,31,${.04+.1*cl(f)})`;x.beginPath();x.roundRect(p,cy+3,Math.min(q,q2),H,9);x.fill();p+=q+6;i++}
}
let op=RM?.86:0,tgt=0,vis=true,t0=0;
new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(stage);
const heroOpen=()=>{const r=stage.getBoundingClientRect(),v=cl((innerHeight*.62-r.top)/(innerHeight*.5));return .8+.24*v};
let last=-1,ls=0;
const heroTick=t=>{requestAnimationFrame(heroTick);if(!vis||document.hidden)return;const dt=Math.min(.05,(t-t0)/1000||0);t0=t;tgt=heroOpen();op+=(tgt-op)*Math.min(1,dt*(op<.7?2.6:7));if(Math.abs(op-last)>.0006){drawIris(op);last=op}if(t-ls>31){ls=t;drawSig(t/1000)}};
if(RM){drawIris(.92);drawSig(0);addEventListener("resize",()=>{drawIris(.92);drawSig(0)})}else{requestAnimationFrame(heroTick);addEventListener("resize",()=>last=-1)}

/* ---------- raqamlar: 0, 1, 2, 3 ... deb sanab, tobora tezlashib haqiqiy songa yetadi (sahifa ochilganda bir marta) ---------- */
[$("tv"),...document.querySelectorAll(".nums li b")].forEach(el=>{let on=false,tx="",N=0,cur=0,raf=0,pre="",suf="",sep="";
const h=document.createElement("span"),w=document.createElement("span");h.className="vh";w.setAttribute("aria-hidden","true");
const show=v=>{cur=v;const t=pre+String(v).replace(/\B(?=(\d{3})+$)/g,sep)+suf,K=w.children;
if(K.length!==t.length)w.replaceChildren(...[...t].map(()=>{const d=document.createElement("span");d.append(document.createElement("span"));return d}));
[...t].forEach((c,i)=>{const d=K[i],k=d.firstChild,g=/\s/.test(c);if(k.textContent!==c)k.textContent=c;const q=g?"sg":"dg";if(d.className!==q){d.className=q;k.className=g?"":"ck"}})};
const run=(from,T)=>{cancelAnimationFrame(raf);if(RM){show(N);return}let t0=0;const big=!from&&N>1000,L=Math.log(N+1);
const f=n=>{t0=t0||n;const t=Math.min(1,(n-t0)/T),p=t<.7?t/.85:1-(1-t)*(1-t)/.51; // avval bir tekis, oxirida silliq sekinlashadi
show(t===1?N:big?Math.min(N,Math.floor(Math.exp(L*p)-1+1e-6)):from+Math.floor((N-from)*p+1e-6));if(t<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)};
el.roll=t=>{if(t===tx)return;const m=t.match(/^(\D*)(\d[\d\s,]*\d|\d)(\D*)$/);tx=t;h.textContent=t;pre=m[1];suf=m[3];sep=(m[2].match(/\D/)||[""])[0];const o=N;N=+m[2].replace(/\D/g,"");
if(on&&cur===o)run(cur,900);else if(!on)show(0)};
const go=()=>{on=true;run(0,N>1000?4000:N>9?1700:1100)};
el.roll(el.textContent);el.replaceChildren(h,w);
new IntersectionObserver((e,o)=>{if(e.some(v=>v.intersectionRatio>=.6)){o.disconnect();go()}},{threshold:.6}).observe(el.closest(".big,li"))});

/* ---------- 2. Galereya ---------- */
const gal=$("gal"),GA=[...gal.children],dots=$("dots");let cur=0,hold=0,gv=false;
dots.innerHTML=GA.map((_,i)=>`<button type="button" aria-label="Video ${i+1}"><i></i></button>`).join("");
const DB=[...dots.children];
const mark=i=>{cur=i;GA.forEach((a,n)=>a.classList.toggle("on",n===i));DB.forEach((b,n)=>{b.classList.toggle("on",n===i);n===i?b.setAttribute("aria-current","true"):b.removeAttribute("aria-current")})};
const go=i=>{i=(i+GA.length)%GA.length;const a=GA[i];gal.scrollTo({left:a.offsetLeft-(gal.clientWidth-a.clientWidth)/2,behavior:RM?"auto":"smooth"})};
mark(0);let gt;
gal.addEventListener("scroll",()=>{cancelAnimationFrame(gt);gt=requestAnimationFrame(()=>{const m=gal.scrollLeft+gal.clientWidth/2;let b=0,d=1e9;GA.forEach((a,i)=>{const q=Math.abs(a.offsetLeft+a.clientWidth/2-m);if(q<d){d=q;b=i}});if(b!==cur){mark(b);stamp=performance.now()}})},{passive:true});
const stop=()=>{hold=1;dots.parentElement.classList.remove("auto")};
$("gp").onclick=()=>{stop();go(cur-1)};$("gn").onclick=()=>{stop();go(cur+1)};
DB.forEach((b,i)=>b.onclick=()=>{stop();go(i)});
["pointerdown","wheel","focusin"].forEach(e=>gal.addEventListener(e,ev=>{if(e!=="wheel"||Math.abs(ev.deltaX)>Math.abs(ev.deltaY))stop()},{passive:true}));
gal.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){e.preventDefault();go(cur+1)}if(e.key==="ArrowLeft"){e.preventDefault();go(cur-1)}});
let stamp=0;if(!RM){new IntersectionObserver(e=>{gv=e[0].isIntersecting;stamp=performance.now();dots.parentElement.classList.toggle("auto",gv&&!hold)},{threshold:.6}).observe(gal);setInterval(()=>{if(gv&&!hold&&!document.hidden&&md.hidden&&performance.now()-stamp>5000){stamp=performance.now();go(cur+1)}},250)}
document.querySelectorAll("[data-sc]").forEach(b=>b.onclick=()=>{const s=$(b.dataset.sc);s.scrollBy({left:+b.dataset.d*s.clientWidth*.7,behavior:RM?"auto":"smooth"})});

/* ---------- 3. Montaj: scroll bilan yuradigan timeline ---------- */
const jr=$("jarayon"),trk=$("trk"),ST=[...$("stp").children],DS=[...$("ds").children],hd=$("hdl"),tl=$("tl");
const FL=[14,22,9,18,12,25],SB=[0,1,2,3,4.1,6.6],SN=SB[5];
trk.innerHTML=FL.map(f=>`<i style="--f:${f};background-image:url(assets/backstage/bs-1-t.webp)"></i>`).join("");
ST.forEach((e,i)=>e.style.left=SB[i]/SN*100+"%");
const CL=[...trk.children];let jp=-1;
/* nutq shaklidagi tovush: so'zlar, pauzalar, mayda cho'qqilar */
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const sp=i=>{const w=Math.max(0,.34+.62*Math.sin(i*.27)+.5*Math.sin(i*.113+1.3)+.3*Math.sin(i*.041+4)),k=Math.min(1,w*.85);return k*(.38+.62*rnd(i))};
const ez=x=>{x=cl(x);return x*x*(3-2*x)},seg=(p,a,b)=>ez((p-a)/(b-a)),mix=(a,b,t)=>a+(b-a)*t;
/* nashr: kadr -> paket -> YouTube */
const pv=(i,v)=>$(i).setAttribute("transform",v),opa=(i,v)=>$(i).setAttribute("opacity",v);
function pubAt(p){
  const a=seg(p,0,.22),d=seg(p,.22,.35),l=seg(p,.35,.45),f=cl((p-.47)/.27),fe=ez(f),n=seg(p,.74,.86),bx=seg(p,.04,.22);
  opa("pbg",seg(p,0,.14));const ce=seg(p,.8,.96),ws=mix(1.12,1.42,ce),wx=mix(1130,800,ce)+mix(70,0,seg(p,.1,.28));opa("yw",seg(p,.1,.26));pv("yw",`translate(${wx} 450) scale(${ws}) translate(-1120 -450)`);
  /* paket yo'li: kubik egri chiziq */
  const P=[[390,500],[470,150],[760,110],[1130,363]],q=1-fe,B=k=>q*q*q*P[0][k]+3*q*q*fe*P[1][k]+3*q*fe*fe*P[2][k]+fe*fe*fe*P[3][k];
  const sc=mix(1.42,.42,fe),x=B(0),y=B(1);
  pv("pk",`translate(${x} ${y}) scale(${sc}) rotate(${Math.sin(f*Math.PI)*-7})`);opa("pk",1-seg(p,.72,.77));
  ["pk0","pk1"].forEach(i=>{opa(i,bx);pv(i,`translate(0 ${mix(150,0,bx)})`)});
  /* kadr: to'liq ekrandan paketga (pk ichidagi koordinatada) */
  const w=mix(1600,340,a),h=w*.5625,cx=mix(800,390,a),cy=mix(450,215,a)+d*300,k=1/1.42;
  pv("cd",`scale(${k}) translate(${cx-w/2-390} ${cy-h/2-500}) scale(${w/1600})`);$("ccr").setAttribute("rx",mix(20,96,a));opa("cd",p>.36?0:1);
  pv("fl",`rotate(${mix(-128,0,l)} -150 -80)`);pv("fr",`rotate(${mix(128,0,l)} 150 -80)`);
  opa("arc2",seg(p,.4,.47)*(1-seg(p,.72,.8)));
  $("pct").textContent=Math.round(fe*100)+"%";opa("s1",seg(p,.42,.47)*(1-n));
  $("yl").setAttribute("width",580*fe);opa("yl",1-seg(p,.8,.9));opa("yl0",seg(p,.42,.47)*(1-seg(p,.8,.9)));
  $("cir").setAttribute("r",n*350);const pp=seg(p,.8,.92);opa("yp",pp);pv("yp",`translate(${1120*(1-pp)} ${372*(1-pp)}) scale(${pp})`);
  const o=seg(p,.82,.94);opa("s2",o);pv("s2",`translate(0 ${mix(14,0,o)})`);
}
function jd(){
  const r=jr.getBoundingClientRect(),q=cl(-r.top/(r.height-innerHeight));if(r.top>innerHeight||r.bottom<0||q===jp)return;jp=q;
  const u=q*SN;let s=0;while(s<4&&u>=SB[s+1])s++;const loc=(u-SB[s])/(SB[s+1]-SB[s]),W=tl.clientWidth;
  hd.style.transform=`translateX(${q*(W-2)}px)`;
  ST.forEach((e,i)=>{e.classList.toggle("on",i===s);e.classList.toggle("dn",i<s)});DS.forEach((e,i)=>e.classList.toggle("on",i===s));
  CL.forEach(c=>c.classList.toggle("on",c.offsetLeft<=q*W));
  const g=s>2?1:s<2?0:ez(loc);$("log").style.clipPath=`inset(0 0 0 ${g*100}%)`;
  $("vf").classList.toggle("off",s>0);$("mw").classList.toggle("off",s!==1);$("ttl").classList.toggle("off",s!==3||loc<.08);$("pub").classList.toggle("off",s<4);
  if(s===4)pubAt(cl(loc/.94));
  /* audio yo'lagi: videodagi kesimlarga mos kliplar, ichida zich to'lqin */
  {const[x,w,h]=fit($("aw")),px=q*w;CL.forEach(c=>{const l=c.offsetLeft,cw=c.clientWidth;x.save();x.beginPath();x.roundRect(l,0,cw,h,6);x.clip();
    x.fillStyle="#1c1c1e";x.fillRect(l,0,cw,h);if(px>l){x.fillStyle="#0c2947";x.fillRect(l,0,Math.min(cw,px-l),h)}
    for(let i=Math.ceil(l/2);i*2<l+cw;i++){const a=Math.max(.6,sp(i)*h*.8);x.fillStyle=i*2<=px?"#6cb4ff":"#55555a";x.fillRect(i*2,(h-a)/2,1.2,a)}x.restore()})}
  /* monitordagi ovoz: chiziqdan keyin shovqin, chiziqdan oldin toza */
  if(s===1){const[x,w,h]=fit($("mw")),px=ez(loc)*w;for(let i=0;i*3<w;i++){const X=i*3,e=Math.sin(Math.PI*X/w)**.6,cln=X<px,a=Math.max(cln?1.5:h*.16*(.5+rnd(i*3)),sp(i)*h*.9)*(cln?e:1);x.fillStyle=cln?"#fff":"rgba(255,255,255,.34)";x.fillRect(X,(h-a)/2,1.4,a)}x.fillStyle="#fff";x.fillRect(px,0,1,h)}
}
let jt=0;const js=()=>{if(!jt)jt=requestAnimationFrame(()=>{jt=0;jd()})};
addEventListener("scroll",js,{passive:true});addEventListener("resize",()=>{jp=-1;js()});jd();ST[0].classList.add("on");DS[0].classList.add("on");

/* menyu rangi ostidagi bo'limga moslashadi */
const HD=document.querySelector("header"),DK=[...document.querySelectorAll(".dark")],hc=()=>HD.classList.toggle("d",DK.some(e=>{const r=e.getBoundingClientRect();return r.top<=30&&r.bottom>30}));
addEventListener("scroll",hc,{passive:true});addEventListener("resize",hc);hc();

/* ---------- 4. Oynalar: video va surat ---------- */
const md=$("md"),RL=[...$("rs").children],BS=[...$("bs").children];let L=GA,k=0;
const show=i=>{k=(i+L.length)%L.length;const a=L[k],ph=L===BS;$("mv").hidden=ph;$("mg").hidden=!ph;$("mv").style.display=ph?"none":"";$("mg").style.display=ph?"":"none";md.classList.toggle("r",/shorts/.test(a.href));$("mq").textContent=(k+1)+" / "+L.length;
if(ph){$("mi").src=a.href;$("mi").alt=a.firstElementChild.alt;$("mt").textContent=a.dataset.cap||""}else if(window.PV){/* ko'rish nusxasi: pleyer o'rnida muqova */let c=$("mc");if(!c){c=document.createElement("div");c.id="mc";const i=new Image,s=document.createElement("span");i.alt="";s.textContent="Saytda video shu oynada ijro etiladi";c.append(i,s);$("mv").append(c);$("mf").style.display="none"}c.firstChild.src=(a.querySelector("img")||{}).src||"assets/works/s/"+a.dataset.id+".webp"}
else $("mf").src="https://www.youtube-nocookie.com/embed/"+a.dataset.id+"?autoplay=1&playsinline=1&rel=0&modestbranding=1"};
const shut=()=>{md.hidden=true;$("mf").src="about:blank";document.documentElement.style.overflow=sv.hidden?"":"hidden";L[k].focus({preventScroll:true});if(L===GA)go(k)};
const wire=l=>l.forEach((a,i)=>a.addEventListener("click",e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
if(l===GA&&i!==cur){e.preventDefault();stop();go(i);return}
e.preventDefault();L=l;show(i);md.hidden=false;document.documentElement.style.overflow="hidden";$("mx").focus()}));
[GA,RL,BS].forEach(wire);
$("mx").onclick=shut;$("mp").onclick=()=>show(k-1);$("mn2").onclick=()=>show(k+1);md.addEventListener("click",e=>{if(e.target===md)shut()});
addEventListener("keydown",e=>{if(md.hidden)return;if(e.key==="Escape")shut();else if(e.key==="ArrowLeft"){e.preventDefault();show(k-1)}else if(e.key==="ArrowRight"){e.preventDefault();show(k+1)}else if(e.key==="Tab"){const f=[$("mp"),$("mn2"),$("mx")],i=f.indexOf(document.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+3)%3].focus()}});
let tx=0;md.addEventListener("touchstart",e=>tx=e.changedTouches[0].clientX,{passive:true});md.addEventListener("touchend",e=>{const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>55)show(k+(d<0?1:-1))},{passive:true});

/* ---------- xizmat oynasi: har bo'limning o'z videolari ---------- */
const sv=$("sv"),SVD=JSON.parse($("svd").textContent);let sb=null;
const vw=n=>n<1e3?"":(n<1e4?String(Math.floor(n/100)/10).replace(".",","):Math.floor(n/1e3))+" ming marta ko‘rilgan";
const card=(v,t)=>{const a=document.createElement("a"),th=document.createElement("div"),im=new Image,i=document.createElement("i"),b=document.createElement("b"),s=document.createElement("span");
a.href=(t?"https://www.youtube.com/shorts/":"https://www.youtube.com/watch?v=")+v[0];a.target="_blank";a.rel="noopener";a.dataset.id=v[0];th.className="th";im.loading=matchMedia("(hover:hover)").matches?"eager":"lazy";im.decoding="sync";im.alt="";im.src="assets/"+(t?"reels/":"works/s/")+v[0]+".webp";i.className="pl";th.append(im,i);b.textContent=v[1];s.textContent=[v[2],vw(v[3]||0)].filter(Boolean).join(", ");a.append(th,b,s);return a};
const svShut=()=>{sv.hidden=true;document.documentElement.style.overflow="";sb&&sb.focus({preventScroll:true})};
document.querySelectorAll("[data-s]").forEach(c=>c.addEventListener("click",e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();sb=c;const d=SVD[c.dataset.s],g=$("svg");
$("svt").textContent=d.t;$("svl").textContent=d.l;$("svb").dataset.goal=d.g;g.replaceChildren();
if(!d.h.length&&!d.v.length){const u=document.createElement("ul");u.className="pts";d.p.forEach(x=>{const l=document.createElement("li");l.textContent=x;u.append(l)});g.append(u)}
if(d.o){const u=document.createElement("ul");u.className="opt";d.o.forEach(([h,t])=>{const l=document.createElement("li"),b=document.createElement("b"),s=document.createElement("span");b.textContent=h;s.textContent=t;l.append(b,s);u.append(l)});g.append(u)}
if(d.n){const a=document.createElement("a");a.className="more prc";a.href="#tariflar";a.textContent="Narxlarni ko‘rish";a.onclick=()=>{svShut();tab($("t-"+d.n))};g.append(a)}
if(d.o){const h=document.createElement("h3");h.className="wk";h.textContent="Ishlar";g.append(h)}
[[d.h,0],[d.v,1]].forEach(([l,t])=>{if(!l.length)return;const q=document.createElement("div");q.className="gd"+(t?" v":"");q.append(...l.map(v=>card(v,t)));g.append(q);wire([...q.children])});
sv.hidden=false;document.documentElement.style.overflow="hidden";$("sp").scrollTop=0;$("sp").focus({preventScroll:true});
if(!window.PV&&d.h.length)for(let k=0;k<d.h.length;k+=20)fetch("/api/views?ids="+d.h.slice(k,k+20).map(v=>v[0]).join(",")).then(r=>r.ok?r.json():{}).then(m=>d.h.forEach(v=>{if(typeof m[v[0]]==="number"){v[3]=m[v[0]];const a=g.querySelector(`[data-id="${v[0]}"] span`);if(a)a.textContent=[v[2],vw(v[3])].filter(Boolean).join(", ")}})).catch(()=>{})}));
$("svx").onclick=svShut;sv.addEventListener("click",e=>{if(e.target===sv)svShut()});$("svb").addEventListener("click",()=>{svShut();pick($("svb").dataset.goal)});
addEventListener("keydown",e=>{if(sv.hidden||!md.hidden)return;if(e.key==="Escape")svShut();else if(e.key==="Tab"){const f=[...sv.querySelectorAll("a,button")],n=e.shiftKey?f[0]:f[f.length-1];if(document.activeElement===n||(e.shiftKey&&document.activeElement===$("sp"))){e.preventDefault();(e.shiftKey?f[f.length-1]:f[0]).focus()}}},true);

/* ---------- mehmonlar: ism ustiga borilganda suhbati tepasidan chiqadi (faqat kompyuterda) ---------- */
{const G=document.querySelector(".gst"),NL=[...G.querySelectorAll(".gn")],V=Object.fromEntries(SVD["podcast-production"].h.map(v=>[v[0],v]));wire(NL);
if(matchMedia("(hover:hover) and (pointer:fine)").matches){const el=(t,c)=>{const e=document.createElement(t);if(c)e.className=c;return e},p=el("span","gp"),th=el("span","th"),im=new Image,a=el("span","gpt"),c=el("span","gpc");p.setAttribute("aria-hidden","true");im.alt="";im.decoding="sync";th.append(im,el("i","pl"));p.append(th,a,c);G.append(p);let cu=null,tm=0;
const src=n=>"assets/works/s/"+n.dataset.id+".webp";
new IntersectionObserver((e,o)=>{if(e.some(x=>x.isIntersecting)){o.disconnect();NL.forEach(n=>{(new Image).src=src(n)})}},{rootMargin:"600px"}).observe(G);
const hide=()=>{clearTimeout(tm);tm=setTimeout(()=>{cu&&cu.classList.remove("on");cu=null;p.classList.remove("in");G.classList.remove("h")},70)};
const pop=n=>{clearTimeout(tm);if(n===cu)return;cu&&cu.classList.remove("on");cu=n;n.classList.add("on");G.classList.add("h");const v=V[n.dataset.id];im.src=src(n);a.textContent=v[1];c.textContent=[v[2],vw(v[3]||0)].filter(Boolean).join(", ");
const g=G.getBoundingClientRect(),r=n.getBoundingClientRect(),W=p.offsetWidth,H=p.offsetHeight,m=r.left+r.width/2,x=Math.max(16,Math.min(innerWidth-W-16,m-W/2)),dw=r.top-H-12<62;
p.style.transition="none";p.classList.remove("in");p.classList.toggle("dw",dw);p.style.left=x-g.left+"px";p.style.top=(dw?r.bottom+10:r.top-H-10)-g.top+"px";p.style.setProperty("--ox",m-x+"px");p.offsetWidth;p.style.transition="";p.classList.add("in")};
NL.forEach(n=>{n.addEventListener("pointerenter",()=>pop(n));n.addEventListener("pointerleave",hide);n.addEventListener("focus",()=>{if(n.matches(":focus-visible"))pop(n)});n.addEventListener("blur",hide)})}}

/* ---------- obyektiv ichidagi ishlar: katakcha kattalashib linzani to'ldiradi ---------- */
{const wl=$("wl"),TL=[...wl.querySelectorAll("a")],HV0=matchMedia("(hover:hover) and (pointer:fine)").matches;let cu=null,zm=null,tm=0;
const big=a=>a.dataset.l==="r"?"assets/reels/"+a.dataset.id+".webp":"assets/works/s/"+a.dataset.id+".webp";
TL.forEach(a=>a.dataset.id=(a.dataset.l==="r"?RL:GA)[a.dataset.i].dataset.id);
const at=(z,a)=>{const w=wl.getBoundingClientRect(),r=a.firstElementChild.getBoundingClientRect();z.style.left=r.left-w.left+"px";z.style.top=r.top-w.top+"px";z.style.width=r.width+"px";z.style.height=r.height+"px";z.style.borderRadius="10px"};
const drop=(z,a)=>{if(!z)return;if(a)at(z,a);else z.style.opacity=0;setTimeout(()=>z.remove(),a?620:560)};
const grow=a=>{if(a===cu)return;const old=zm;cu=a;zm=document.createElement("div");zm.className="zm";const s=new Image,z=zm;s.alt="";s.src=a.firstElementChild.src;zm.append(s);
const h=new Image;h.onload=()=>{s.src=h.src};h.src=big(a);
at(zm,a);wl.append(zm);wl.classList.add("ho");zm.offsetWidth;Object.assign(zm.style,{left:0,top:0,width:"100%",height:"100%",borderRadius:"50%"});if(old)setTimeout(()=>old.remove(),RM?0:620)};
const back=()=>{clearTimeout(tm);const z=zm,a=cu;zm=cu=null;drop(z,a);setTimeout(()=>{if(!zm)wl.classList.remove("ho")},620)};
const open=a=>{L=a.dataset.l==="r"?RL:GA;show(+a.dataset.i);md.hidden=false;document.documentElement.style.overflow="hidden";$("mx").focus()};
if(HV0){wl.addEventListener("pointermove",e=>{const a=e.target.closest("a");if(!a||a===cu)return;clearTimeout(tm);tm=setTimeout(()=>grow(a),zm?170:70)},{passive:true});wl.addEventListener("pointerleave",back);
wl.addEventListener("click",e=>{if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();const a=cu||e.target.closest("a");if(a)open(a)})}
else{/* telefon: bosilsa kattalashadi, yana bosilsa ochiladi; tegilmasa navbat bilan o'zi chiqadi */
let us=0,on=false;wl.addEventListener("click",e=>{e.preventDefault();us=performance.now();if(cu){open(cu);return}const a=e.target.closest("a");if(a)grow(a)});
new IntersectionObserver(e=>on=e[0].isIntersecting,{threshold:.5}).observe(wl);
if(!RM)setInterval(()=>{if(!on||document.hidden||!md.hidden||performance.now()-us<5000)return;if(cu){back();return}
const w=wl.getBoundingClientRect(),c=TL.filter(a=>{const r=a.getBoundingClientRect();return r.left>w.left+w.width*.16&&r.right<w.right-w.width*.16});if(c.length)grow(c[Math.random()*c.length|0])},2600)}}

/* ---------- kamera: rang sichqoncha kirgan nuqtadan diafragmadek ochiladi ---------- */
const CM=[...document.querySelectorAll(".cam")],HV=matchMedia("(hover:hover) and (pointer:fine)").matches;
CM.forEach(c=>{const at=e=>{const r=c.getBoundingClientRect();c.style.setProperty("--x",(e.clientX-r.left)/r.width*100+"%");c.style.setProperty("--y",(e.clientY-r.top)/r.height*100+"%")};
if(HV){c.addEventListener("pointerenter",e=>{c.lastElementChild.style.transition="none";at(e);c.offsetWidth;c.lastElementChild.style.transition="";c.classList.add("in")});c.addEventListener("pointerleave",e=>{at(e);c.classList.remove("in")})}});
if(!HV){const o=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle("in",e.isIntersecting)),{rootMargin:"-28% 0px -28% 0px"});CM.forEach(c=>o.observe(c))}
/* ---------- 5. Menyu, tariflar ---------- */
const nav=o=>{document.body.classList.toggle("no",o);$("nb").setAttribute("aria-expanded",o)};
$("nb").onclick=()=>nav(!document.body.classList.contains("no"));$("mn").onclick=()=>nav(false);
document.querySelector("header .btn").addEventListener("click",()=>nav(false));
addEventListener("keydown",e=>{if(e.key==="Escape")nav(false)});matchMedia("(min-width:821px)").addEventListener("change",()=>nav(false));
$("top").onclick=()=>scrollTo({top:0});
const TB=[...$("seg").children],tab=t=>TB.forEach(b=>{const on=b===t;b.classList.toggle("on",on);b.setAttribute("aria-selected",on);b.tabIndex=on?0:-1;$(b.getAttribute("aria-controls")).classList.toggle("on",on)});
TB.forEach((b,i)=>{b.onclick=()=>tab(b);b.onkeydown=e=>{const d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){const n=TB[(i+d+3)%3];tab(n);n.focus()}}});tab(TB[0]);
const f=$("f"),msg=$("msg"),GM={podkast:"Podcast production",reels:"Reels va short-form",tadbir:"Tadbir yoki safar syomkasi"};
const pick=v=>{const r=[...f.querySelectorAll("input[name=goal]")].find(i=>i.value===v);if(r)r.checked=true};
const setT=v=>{$("tf").value=v;$("tg").hidden=!v;$("tgt").textContent=v};
document.querySelectorAll("[data-tarif]").forEach(a=>a.addEventListener("click",()=>{pick(GM[a.dataset.pk]);setT(a.dataset.tarif)}));$("tgx").onclick=()=>setT("");

/* ---------- 6. Buyurtma formasi (eski mantiq saqlangan) ---------- */
const SHEET_URL=""; /* Google Apps Script manzili shu yerga qo'yiladi */
const w=$("wn"),MO=["yanvar","fevral","mart","aprel","may","iyun","iyul","avgust","sentabr","oktabr","noyabr","dekabr"],n0=new Date();
w.min=n0.getFullYear()+"-"+String(n0.getMonth()+1).padStart(2,"0")+"-"+String(n0.getDate()).padStart(2,"0");
w.addEventListener("click",()=>{try{w.showPicker()}catch(_){}});
const X={"podcast-production":"Podcast production","youtube-kontent":"YouTube kanal uchun video","reels-short-form":"Reels va short-form","tadbir-syomkasi":"Tadbir yoki safar syomkasi","travel-event-video":"Tadbir yoki safar syomkasi","online-kurs-kontenti":"Online kurs kontenti"},xq=new URLSearchParams(location.search).get("x");if(xq&&X[xq])pick(X[xq]);
const fd=s=>{const p=s.split("-");return +p[2]+"-"+MO[+p[1]-1]+", "+p[0]};
const btn=f.querySelector("button[type=submit]");let busy=false;
function fireworks(){
if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;
const cv=document.createElement("canvas");cv.setAttribute("aria-hidden","true");cv.style.cssText="position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:200;transition:opacity .5s";document.body.appendChild(cv);
const cx=cv.getContext("2d"),dpr=Math.min(devicePixelRatio||1,2);let W=0,H=0;
const rs=()=>{W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0)};rs();addEventListener("resize",rs);
const rk=[],pt=[],T0=performance.now(),at=[0,260,620,980,1340,1700,2060,2420];let ni=0;
const launch=()=>{const x1=W*(.12+Math.random()*.76);rk.push({x0:x1+(Math.random()-.5)*120,x1,y1:H*(.14+Math.random()*.34),s:performance.now(),d:620+Math.random()*180,h:Math.random()*360})};
const boom=r=>{const n=Math.round(70+Math.random()*30);for(let i=0;i<n;i++){const a=Math.random()*6.2832,sp=Math.sqrt(Math.random())*5.2+.8;pt.push({x:r.x1,y:r.y1,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,l:1,dc:.011+Math.random()*.012,h:r.h+(Math.random()-.5)*45,z:1.4+Math.random()*1.4})}};
const ease=t=>1-Math.pow(1-t,3);
const step=t=>{const e=t-T0;
while(ni<at.length&&e>=at[ni]){launch();ni++}
cx.globalCompositeOperation="destination-out";cx.fillStyle="rgba(0,0,0,.2)";cx.fillRect(0,0,W,H);
cx.globalCompositeOperation="lighter";
for(let i=rk.length-1;i>=0;i--){const r=rk[i],k=Math.min(1,(t-r.s)/r.d),x=r.x0+(r.x1-r.x0)*k,y=H+10+(r.y1-H-10)*ease(k);cx.fillStyle="hsl("+r.h+",100%,75%)";cx.beginPath();cx.arc(x,y,2.2,0,6.2832);cx.fill();
if(Math.random()<.9)pt.push({x,y,vx:(Math.random()-.5)*.6,vy:Math.random()*.8,l:.6,dc:.05,h:r.h,z:1});
if(k>=1){boom(r);rk.splice(i,1)}}
for(let i=pt.length-1;i>=0;i--){const p=pt[i];p.vx*=.985;p.vy=p.vy*.985+.045;p.x+=p.vx;p.y+=p.vy;p.l-=p.dc;if(p.l<=0){pt.splice(i,1);continue}
cx.fillStyle="hsla("+p.h+",100%,"+(55+p.l*20)+"%,"+p.l+")";cx.beginPath();cx.arc(p.x,p.y,p.z,0,6.2832);cx.fill()}
if(e<3600||rk.length||pt.length)requestAnimationFrame(step);else{removeEventListener("resize",rs);cv.style.opacity=0;setTimeout(()=>cv.remove(),600)}};
requestAnimationFrame(step)}
f.onsubmit=async e=>{e.preventDefault();if(busy)return;const d=new FormData(f);if(d.get("website"))return;d.set("when",fd(d.get("when")));
busy=true;btn.disabled=true;fireworks();
if(!SHEET_URL){const m=`Assalomu alaykum! Saytingiz orqali buyurtma qoldirmoqchiman.\n\n👤 Ism: ${d.get("name")}\n📞 Aloqa: ${d.get("contact")}\n🎯 Maqsad: ${d.get("goal")}${d.get("tarif")?"\n📦 Tarif: "+d.get("tarif"):""}\n📅 Qachonga: ${d.get("when")}\n💰 Byudjet: ${d.get("budget")}`,u="https://t.me/Hojimuqonn?text="+encodeURIComponent(m);
if(window.PV){msg.textContent="Bu ko‘rish nusxasi. Saytda shu yerda Telegram ochiladi.";busy=false;btn.disabled=false;return}
let s=3;const say=()=>{msg.textContent="Rahmat, arizangiz tayyor. "+s+" soniyadan keyin Telegram’ga o‘tamiz…"};say();const iv=setInterval(()=>{s--;if(s>0)say()},1000);setTimeout(()=>{clearInterval(iv);msg.textContent="Telegram ochilmoqda…";location.href=u},3000);return}
msg.textContent="Yuborilmoqda…";const wait=new Promise(r=>setTimeout(r,3000));
try{await Promise.all([fetch(SHEET_URL,{method:"POST",mode:"no-cors",body:new URLSearchParams(d)}),wait]);f.reset();setT("");msg.textContent="Rahmat! Arizangiz qabul qilindi, tez orada bog‘lanaman."}
catch(_){await wait;msg.textContent="Yuborib bo‘lmadi. Telegram orqali yozing: @Hojimuqonn"}
busy=false;btn.disabled=false};
addEventListener("pageshow",e=>{if(e.persisted){busy=false;btn.disabled=false;msg.textContent=""}});
