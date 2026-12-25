import json,re,os,shutil,html
A=os.path.dirname(os.path.abspath(__file__))+'/';G=os.path.abspath(A+'../..')+'/'
T=json.load(open(G+'assets/tariflar.json',encoding='utf-8'))
fm=lambda n:f"{n:,}".replace(",","\u00a0")
W=[("fH5wDjrCsBI","Genofondimiz xavf ostidami? Shahlo Turdikulova","Fikr yetakchilari",53721),
("7XyOs1r5JRU","Bitta YouTube kanaldan 55 000 $. Oybek Bozorov","Soha vakili podkasti",657),
("L2YAq8itUDM","Taqdirga iymon keltirish, radikalizm va zamonaviy hayot","Fikr yetakchilari",314106),
("EjyTJu69bEI","Quruvchilar yo'l qo'yadigan eng katta xato: necha kvadratli uylar tezroq sotiladi?","Shaxobiddin Islambekov",31),
("QUCKsQlBOEs","Jadidlar G'arb loyihasimi yoki millat qahramonlari? Maksud Askarov","Fikr yetakchilari",31389),
("PuxD8ThC3-U","Saroy masxarabozlari: din kulgiga qarshimi?","Fikr yetakchilari",120018),
("56MgY3AdyxY","Sayohat uchun nega aynan Yevropa?","SamTraveluz",330),
("Rlbwutwm6vs","Nega mehmonlarga savollarni oldindan bermaymiz? 3 yillik sarhisob","Fikr yetakchilari",30891),
("kdo2nD-fYWw","Noldan boshlab top-IT menejer bo'lish sirlari. Shavkat Karimov","Soha vakili podkasti",2688),
("GQxH5K4hQxQ","Gumanoid robotlar, AI startap va logistika. Akmal Paiziev","Fikr yetakchilari",13365),
("OdDpfLR6Ye8","Tadbirkorlik falsafasi va rivojlanish yo'li. Abdukarim Mirzayev","Fikr yetakchilari",71841),
("zWl2hJdDJss","Ramazon Temirov: jangchi uchun eng qiyin sinov nima?","Soha vakili podkasti",31640),
("VeqjshKcRYI","Kuniga 4000 ta somsa va 300 xodim. Bosim Bobo imperiyasi","Soha vakili podkasti",120081),
("wyULmvkAKmo","Mazhab, diniy ta'lim va konspirologiya. Abror Muxtor Aliy","Fikr yetakchilari",811322),
("_KWBw6mrXLU","O'zbek parlamentiga ishonch, energetika islohoti va ta'lim","Fikr yetakchilari",324690),
("bsPky9leQ3o","Dadam bilan unutilmas safar: Turkiya","Nasrullo Tojiyev",342),
("gV_9UrX5TlU","Shaxsiy brendni qaysi yo'ldan boshlash kerak? G'anisher Otaboyev","Soatov Mirjalol",3346),
("rUyQ7KiMm3U","18–25 yosh bo'lsangiz, millionlarni topishga kech emas","Soatov Mirjalol",18582),
("9qGSB5K0Mgw","Diqqatingiz o'g'irlanmoqda, ehtiyot bo'ling","Soatov Mirjalol",10482),
("7FcBJMtUiH4","Dasturlashni o'rganish uchun universitetdan voz kechganman","PDP Academy",4276),
("WWQlabnxy6Q","Eng yosh IELTS 9.0 sohibi bilan ochiq suhbat","Abdurazzoq Khanov",17999),
("fCoziXAD0R8","Coworkinglar qanday pul ishlaydi? C-Space asoschisi bilan","Alisher Avazov",5123)]
R=["k2mtu2Mzdis","5S9v-RQnA9Y","qoZgty7zj3k","rcuNMoPYFzE","NfDzzGq8DSA","MG7dX3oIPIw","Of_h9_sIgqA","6u85-6hBKw8","dd6frqlIVOk","Q0XDRWfl53Q"]
def fv(n):
    if n<1000:return ""
    if n<10000:return str(n//100/10).replace('.',',').replace(',0','')+" ming marta ko'rilgan"
    return f"{n//1000} ming marta ko'rilgan"
works="".join(f'<a class="vcard" data-id="{i}" href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener"><div class="th"><img src="assets/works/{i}.webp" srcset="assets/works/s/{i}.webp 720w, assets/works/{i}.webp 1120w" sizes="(max-width:640px) 86vw, min(980px,82vw)" width="1120" height="630" alt=""{"" if n<2 else " loading=lazy"} decoding="sync"><i class="pl"></i></div><div class="cp"><div><b>{t}</b><span>{c}</span></div><span class="vw" data-vw>{fv(v)}</span></div></a>' for n,(i,t,c,v) in enumerate(W))
reels="".join(f'<a href="https://www.youtube.com/shorts/{i}" data-id="{i}" target="_blank" rel="noopener" aria-label="Reels {n+1}"><img src="assets/reels/{i}.webp" width="540" height="960" alt="" loading="lazy" decoding="sync"><i class="pl"></i></a>' for n,i in enumerate(R))
U={"podkast":("Podkast","epizod"),"reels":("Reels","dona"),"tadbir":("Tadbir","tadbir")}
pk={p["id"]:p for p in T["paketlar"]};tar=[]
for pid,(nm,un) in U.items():
    p=pk[pid];o=f'<div class="pp{" on" if pid=="podkast" else ""}" id="p-{pid}" role="tabpanel" aria-labelledby="t-{pid}"><p class="note">{p["izoh"]}</p><div class="tr3">'
    for t in p["tariflar"]:
        h=t.get("tavsiya");li="".join(f"<li>{x}</li>" for x in t["ichida"])
        if t.get("minimal_soni"):li+=f'<li>Oyiga kamida {t["minimal_soni"]} ta: {fm(t["oylik_jami_10ta"])} so\'m</li>'
        li+=f'<li>{t["tuzatish"]} {"martagacha" if pid=="podkast" and t["id"]=="premium" else "marta"} bepul tuzatish</li>'
        lab=html.escape(f'{nm} · {t["nomi"]} ({fm(t["narx"])} so\'m/{un})'.replace("\u00a0"," "),quote=True)
        o+=f'<div class="t{" hot" if h else ""}"><h3>{t["nomi"]}{"<em>Tavsiya</em>" if h else ""}</h3><div class="p">{fm(t["narx"])}</div><small>so\'m / {un}</small><ul>{li}</ul><a class="btn{"" if h else " g"}" href="#buyurtma" data-pk="{pid}" data-tarif="{lab}">Buyurtma berish</a></div>'
    o+='</div>'
    if pid=="podkast":
        s=p["shartnoma"];b={t["id"]:t for t in p["tariflar"]}
        o+=f'<div class="bx full"><h3>{s["nomi"]}</h3><p class="note">{s["shart"]}</p><table class="stk"><thead><tr><th>Tarif</th><th>Oddiy narx</th><th>Shartnoma bilan, 1 epizod</th><th>Oyiga, 2 epizod</th><th>6 oy jami, 12 epizod</th></tr></thead><tbody>'
        sm=lambda x:f"<small>{x}</small>" if x else ""
        for r in s["tariflar"]:
            q=b[r["tarif"]];x=" · ".join(filter(None,[f'{r["jami_reels"]} ta reels' if r.get("jami_reels") else "",f'{fm(r["tejash"])} tejaladi' if r.get("tejash") else ""]))
            o+=f'<tr><td>{q["nomi"]}</td><td data-l="Oddiy narx"><div>{fm(q["narx"])}{sm(str(q["reels"])+" ta reels" if q.get("reels") else "")}</div></td><td data-l="Shartnoma, 1 epizod"><div>{fm(r["epizod_narxi"])}{sm(str(r["reels_epizodga"])+" ta reels" if r.get("reels_epizodga") else "")}</div></td><td data-l="Oyiga, 2 epizod">{fm(r["oyiga"])}</td><td data-l="6 oy jami"><div><b>{fm(r["jami"])}</b>{sm(x)}</div></td></tr>'
        o+='</tbody></table></div>'
    tar.append(o+'</div>')
seg="".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if k=="podkast" else "false"}"{" class=on" if k=="podkast" else ""}>{v[0]}</button>' for k,v in U.items())
ex=""
for q in T["qoshimcha_xizmatlar"]:
    rows="".join(f'<div class="row"><span>{v["nomi"]}</span><b>{fm(v["narx"])}</b></div>' for v in q.get("variantlar",[]))
    rows+=f'<div class="row"><span>{"1 ta reels narxi" if q.get("variantlar") else "1 ta otziv"}</span><b>{fm(q["dona_narxi"])}</b></div>'
    ex+=f'<div class="bx"><h3>{q["nomi"]}</h3><p class="note">{q["izoh"]}</p>{rows}</div>'
tm="".join(f'<div><b>{s["nomi"]}</b><span>{s["matn"]}</span></div>' for s in T["shartlar"])
bs=json.load(open(A+'backstage.json',encoding='utf-8'))
back="".join(f'<a href="{a}" style="--r2:{r}" data-cap="{c}"><img src="{t}" width="{w}" height="{h}" alt="{al}" loading="lazy" decoding="sync"></a>' for a,r,c,t,w,h,al in bs)
assert len(bs)==7
src=open(G+'tools/build_services.py',encoding='utf-8').read();ns={}
exec(src[:src.index('# DATA-END')],ns)
VJ=json.load(open(A+'views.json'));KN={i:(t,c,v) for i,t,c,v in W}
CAP={'JcXFes2h7rs':'IELTS writing ballimni 6.0 dan 8.0 ga ko'+'‘targan 5 qadam','tS5p0adKiYU':'Siz bilmagan soliq “sxema”lari, “obnalchi”lar va xalqni aldash. Murod Muhammedjanov'}
TY=lambda t:re.sub(r'\s+',' ',re.sub(r"([oOgG])['’]",r"\1‘",t).replace("'","’").replace('? | ','? ').replace(' | ',': ').replace(' - ','. ').replace(' – ','. '))
def it(i,t):
    if i in KN:return [i,TY(KN[i][0]),KN[i][1],KN[i][2]]
    c,v=VJ.get(i,["",0]);return [i,CAP.get(i) or TY(t),c or "Fikr yetakchilari",v]
RT={x[0]:x[2] for x in ns['VIDEOS']['reels-short-form']}
rl=lambda *a:[[i,TY(RT[i]),"",0] for i in a]
SVD={}
for sl,t,g,sh,le,pt in ns['SERVICES']:
    v=ns['VIDEOS'][sl]
    SVD[sl]=dict(t=t,g=g,l=TY(le),p=[TY(x) for x in pt],h=[] if sl.startswith('reels') else [it(x[0],x[2]) for x in v],v=rl(*[x[0] for x in v]) if sl.startswith('reels') else [])
SVD['tadbir-syomkasi']['v']=rl('NfDzzGq8DSA')
SVD['travel-event-video'].update(h=[it('bsPky9leQ3o','')],v=rl('Q0XDRWfl53Q'))
SVD['tadbir-syomkasi']['h']=[]
SVD['podcast-production']['o']=[["Syomka",TY("2–3 kamera va alohida mikrofon.")],["Montaj",TY("Kesish, rang va ovozni tozalash.")],["Qisqa videolar",TY("Epizoddan reels ham tayyorlab beraman.")]]
SVD['podcast-production']['n']='podkast'
SVD['youtube-kontent']['o']=[["Alohida video",TY("Intervyu, suhbat yoki boshqa formatdagi bitta video: syomka, montaj va nashrga tayyorlash.")],[TY("Kanalni to'liq yuritish"),TY("Podkast yoki kanalingiz to'liq menda bo'ladi: syomka, montaj, muqova, yuklash va nashr.")]]
svd=json.dumps(SVD,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
b=open(A+'body.html',encoding='utf-8').read()
# obyektiv ichidagi yurib turuvchi katakchalar
def wrow(l,k,v):
    c=''.join(f'<a tabindex="-1" data-l="{k}" data-i="{n}" href="https://www.youtube.com/{"shorts/" if v else "watch?v="}{i}" target="_blank" rel="noopener"><img src="assets/{"reels" if v else "works"}/t/{i}.webp" width="{198 if v else 336}" height="{352 if v else 189}" alt="" decoding="async"></a>' for n,i in l)
    return f'<div class="wr{" v" if v else ""}"><div>{c}{c}</div></div>'
_w=[(n,x[0]) for n,x in enumerate(W)];wall=wrow(_w[0:7],'g',0)+wrow([(n,R[n]) for n in(0,5,3,7,1,8,4,2,9,6)],'r',1)+wrow(_w[7:14],'g',0)+wrow(_w[14:],'g',0)
for k,v in dict(WALL=wall,WORKS=works,REELS=reels,SEG=seg,TAR="".join(tar),EXTRA=ex,TERMS=tm,BACK=back).items():
    assert '{{'+k+'}}' in b,k
    b=b.replace('{{'+k+'}}',v)
# tipografik apostrof: faqat ko'rinadigan matnda
def typ(m):
    s=m.group(1);s=re.sub(r"([oOgG])'",r"\1‘",s);return '>'+re.sub(r'"([^"]*)"',r'“\1”',s.replace("'","’"))+'<'
b=re.sub(r">([^<>]*)<",typ,b)
b=b.replace('{{SVD}}',svd)
js=open(A+'apple.js',encoding='utf-8').read()
import hashlib
from PIL import Image
os.makedirs(G+'assets/works/s',exist_ok=True)
for i in sorted(f[:-5] for f in os.listdir(G+'assets/works') if f.endswith('.webp')): # xizmat oynasi va galereya uchun 720w
    if not os.path.exists(G+f'assets/works/s/{i}.webp'):Image.open(G+f'assets/works/{i}.webp').convert('RGB').resize((720,405),Image.LANCZOS).save(G+f'assets/works/s/{i}.webp',quality=76,method=6)
for i,*_ in W:
    if not os.path.exists(G+f'assets/works/t/{i}.webp'):os.makedirs(G+'assets/works/t',exist_ok=True);Image.open(G+f'assets/works/{i}.webp').convert('RGB').resize((336,189),Image.LANCZOS).save(G+f'assets/works/t/{i}.webp',quality=72,method=6)
for i in R:
    if not os.path.exists(G+f'assets/reels/t/{i}.webp'):os.makedirs(G+'assets/reels/t',exist_ok=True);Image.open(G+f'assets/reels/{i}.webp').convert('RGB').resize((198,352),Image.LANCZOS).save(G+f'assets/reels/t/{i}.webp',quality=72,method=6)
VR={}
for f in('apple.css','apple.js','views2.js','sp.js'):
    d=open(A+f,'rb').read().replace(b'views?total=1',b'views?total=%d'%len({x[0] for v in ns['VIDEOS'].values() for x in v}));open(G+'assets/'+f,'wb').write(d);VR[f]=hashlib.md5(d).hexdigest()[:8]
vv=lambda t:re.sub(r'assets/(apple\.css|apple\.js|views2\.js|sp\.js)"',lambda m:f'assets/{m[1]}?v={VR[m[1]]}"',t)
head=open(A+'head.html',encoding='utf-8').read()
page=vv(head+'<link rel="stylesheet" href="/assets/apple.css">\n</head>\n<body>\n'+b+'\n<script src="/assets/apple.js"></script>\n</body>\n</html>\n')
page=re.sub(r'(["\s(])assets/',r'\1/assets/',page)
open(G+'index.html','w',encoding='utf-8').write(page)
# ---------- xizmat sahifalari
hdr=b[b.index('<header>'):b.index('<main>')].replace('href="#"','href="/"').replace('href="#','href="/#').replace('"assets/','"/assets/')
ftr=b[b.index('<footer>'):b.index('</footer>')+9].replace('<button type="button" id="top">Yuqoriga</button>','')
mdl=b[b.index('<div class="md" id="md"'):]
mdl=re.sub(r'<figure id="mg">.*?</figure>','',mdl,flags=re.S)
E=html.escape;BA=ns['BASE'];NM=ns['NAME']
for sl,t,g,sh,le,pt in ns['SERVICES']:
    d=SVD[sl];url=f"{BA}/xizmatlar/{sl}/";full=f"{t} | Hojimuqon, Nodatiy"
    def cards(l,v):
        if not l:return ''
        o=''
        for n,(i,ti,ch,vw) in enumerate(l):
            href=("https://www.youtube.com/shorts/" if v else "https://www.youtube.com/watch?v=")+i;src='/assets/'+('reels/' if v else 'works/'+('s/' if os.path.exists(G+f'assets/works/s/{i}.webp') else ''))+i+'.webp'
            o+=f'<a href="{href}" data-id="{i}" target="_blank" rel="noopener"><div class="th"><img src="{src}" width="{540 if v else 720}" height="{960 if v else 405}" alt=""{" loading=lazy" if n>2 else ""} decoding="sync"><i class="pl"></i></div><b>{E(ti)}</b>'+(f'<span>{E(ch)}{", " if fv(vw) else ""}<i data-vw style="font-style:normal">{fv(vw).replace(chr(39),"‘")}</i></span>' if ch else '')+'</a>'
        return f'<div class="gd{" v" if v else ""}">{o}</div>'
    al=d['h']+d['v']
    gr=[{"@type":"Service","name":t,"description":le,"url":url,"areaServed":"UZ","provider":{"@type":"Person","name":NM,"alternateName":"Hojimuqon","url":BA+"/"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Bosh sahifa","item":BA+"/"},{"@type":"ListItem","position":2,"name":"Xizmatlar","item":BA+"/#xizmatlar"},{"@type":"ListItem","position":3,"name":t,"item":url}]}]
    if al:gr.append({"@type":"ItemList","name":t+": qilingan ishlar","numberOfItems":len(al),"itemListElement":[{"@type":"ListItem","position":n+1,"name":x[1],"url":("https://www.youtube.com/shorts/" if x in d['v'] else "https://www.youtube.com/watch?v=")+x[0]} for n,x in enumerate(al)]})
    ld=json.dumps({"@context":"https://schema.org","@graph":gr},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    opt='<ul class="opt">'+''.join(f'<li><b>{E(x)}</b><span>{E(y)}</span></li>' for x,y in d['o'])+'</ul>' if d.get('o') else '<ul class="pts">'+''.join(f'<li>{E(x)}</li>' for x in d['p'])+'</ul>'
    pr='<a class="btn g" href="/#tariflar">Narxlarni ko‘rish</a>' if sl in('podcast-production','reels-short-form','tadbir-syomkasi') else ''
    ot=''.join(f'<a href="/xizmatlar/{x[0]}/">{E(x[1])}</a>' for x in ns['SERVICES'] if x[0]!=sl)
    h=f"""<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(le)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="/llms-full.txt" title="Sayt tavsifi (AI va agentlar uchun)">
<link rel="icon" href="/assets/icon-nk-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nodatiy">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(full)}">
<meta property="og:description" content="{E(le)}">
<meta property="og:image" content="{BA}/assets/og-4-uz.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<link rel="stylesheet" href="/assets/apple.css">
{'<script src="/assets/views2.js" defer></script>' if d['h'] else ''}
</head>
<body class="sv1">
{hdr}<main class="w">
<nav class="cr" aria-label="Sahifa yo‘li"><a href="/">Bosh sahifa</a> / <a href="/#xizmatlar">Xizmatlar</a></nav>
<h1>{E(d['t'])}</h1><p class="lead">{E(d['l'])}</p>
<div class="bt"><a class="btn" href="/?x={sl}#buyurtma">Buyurtma berish</a>{pr}</div>
{opt}
{'<h2 class="wk" style="font-size:1.75rem;letter-spacing:-.022em">Ishlar</h2>'+cards(d['h'],0)+cards(d['v'],1) if al else ''}
<div class="end"><h3>Shunday ish kerakmi?</h3><a class="btn" href="/?x={sl}#buyurtma">Buyurtma berish</a></div>
<h2 class="wk" style="font-size:1.75rem;letter-spacing:-.022em">Boshqa xizmatlar</h2><div class="ot">{ot}</div>
</main>
{ftr}
{mdl}
<script src="/assets/sp.js"></script>
</body>
</html>
"""
    os.makedirs(G+f'xizmatlar/{sl}',exist_ok=True);open(G+f'xizmatlar/{sl}/index.html','w',encoding='utf-8').write(vv(h))
import subprocess,sys
subprocess.run([sys.executable,G+'tools/site/i18n.py'],check=True)
