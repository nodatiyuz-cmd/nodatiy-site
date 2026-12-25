/* Jonli ko'rilishlar: /api/views. Xato bo'lsa HTML dagi qiymat qoladi. */
/* scroll paytida kartalar kursor ostida kattalashib-kichraymasin (muqova miltillashining sababi) */
(()=>{let t;const H=document.documentElement;addEventListener("scroll",()=>{clearTimeout(t);H.classList.add("sc");t=setTimeout(()=>H.classList.remove("sc"),130)},{capture:true,passive:true})})();
(()=>{
const NB="\u00a0",fm=n=>Math.round(n).toLocaleString("en-US").replace(/,/g,NB),tv=document.getElementById("tv");
if(tv)fetch("/api/views?total=72").then(r=>r.ok?r.json():{}).then(d=>{if(typeof d.total!=="number"||d.total<1e6)return;tv.roll?tv.roll(fm(d.total)):tv.textContent=fm(d.total);tv.parentElement.classList.add("is-live")}).catch(()=>{});
const els=[...document.querySelectorAll("a[data-id]")].filter(a=>a.querySelector("[data-vw]"));
const f1=n=>n<1e4?String(Math.floor(n/100)/10).replace(".",",")+NB+"тыс.":n<1e6?Math.floor(n/1e3)+NB+"тыс.":String(Math.floor(n/1e5)/10).replace(".",",")+NB+"млн";
for(let k=0;k<els.length;k+=20){const p=els.slice(k,k+20);fetch("/api/views?ids="+p.map(a=>a.dataset.id).join(",")).then(r=>r.ok?r.json():{}).then(d=>p.forEach(a=>{const c=d[a.dataset.id];if(typeof c==="number"&&c>=1000)a.querySelector("[data-vw]").textContent=f1(c)+" просмотров"})).catch(()=>{})}
})();
