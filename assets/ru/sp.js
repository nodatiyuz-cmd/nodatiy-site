/* xizmat sahifasi: video sahifaning o'zida ochiladi */
const $=i=>document.getElementById(i),md=$("md"),GD=[...document.querySelectorAll(".gd a")];let L=[],k=0;
const show=i=>{k=(i+L.length)%L.length;const a=L[k];md.classList.toggle("r",/shorts/.test(a.href));$("mq").textContent=(k+1)+" / "+L.length;$("mf").src="https://www.youtube-nocookie.com/embed/"+a.dataset.id+"?autoplay=1&playsinline=1&rel=0&modestbranding=1"};
const shut=()=>{md.hidden=true;$("mf").src="about:blank";document.documentElement.style.overflow="";L[k].focus({preventScroll:true})};
GD.forEach(a=>a.addEventListener("click",e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();L=[...a.parentNode.children];md.hidden=false;show(L.indexOf(a));document.documentElement.style.overflow="hidden";$("mx").focus()}));
$("mx").onclick=shut;$("mp").onclick=()=>show(k-1);$("mn2").onclick=()=>show(k+1);md.addEventListener("click",e=>{if(e.target===md)shut()});
addEventListener("keydown",e=>{if(md.hidden)return;if(e.key==="Escape")shut();else if(e.key==="ArrowLeft")show(k-1);else if(e.key==="ArrowRight")show(k+1);else if(e.key==="Tab"){const f=[$("mp"),$("mn2"),$("mx")],i=f.indexOf(document.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+3)%3].focus()}});
let tx=0;md.addEventListener("touchstart",e=>tx=e.changedTouches[0].clientX,{passive:true});md.addEventListener("touchend",e=>{const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>55)show(k+(d<0?1:-1))},{passive:true});
const nb=$("nb"),nav=o=>{document.body.classList.toggle("no",o);nb.setAttribute("aria-expanded",o)};nb.onclick=()=>nav(!document.body.classList.contains("no"));$("mn").onclick=()=>nav(false);
