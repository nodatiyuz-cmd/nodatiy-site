"""Ruscha (/ru/) va inglizcha (/en/) nusxalar. build.py oxirida o'zi ishga tushadi.
Lug'at: i18n.tsv (o'zbekcha <TAB> ruscha <TAB> inglizcha). Lug'atda yo'q matn chiqsa, to'xtaydi va ro'yxatini beradi."""
import re,html,json,os,hashlib,glob
A=os.path.dirname(os.path.abspath(__file__))+'/';G=os.path.abspath(A+'../..')+'/';B='https://nodatiy.com'
nz=lambda s:re.sub(r'\s+',' ',re.sub('[‘’ʻʼ`]',"'",re.sub('[“”]','"',s))).strip()
D={'ru':{},'en':{}}
for l in open(A+'i18n.tsv',encoding='utf-8').read().split('\n'):
    if l.strip():
        u,r,e=l.split('\t');D['ru'][nz(u)]=r;D['en'][nz(u)]=re.sub(r"(\w)'(\w)",r'\1’\2',e)
MISS=set();NB='\u00a0'
def num(s,L):return s if s.startswith('+') else re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))',',' if L=='en' else NB,s)
P=[(r"([\d,]+) ming marta ko'rilgan",lambda m,L:m[1]+NB+'тыс. просмотров' if L=='ru' else m[1].replace(',','.')+'K views'),
(r"so'm / (\w+)",lambda m,L:('сум / ' if L=='ru' else 'UZS / ')+tr(m[1],L)),
(r"(Podkast|Reels|Tadbir) · (.+) \(([\d ]+) so'm/(\w+)\)",lambda m,L:f"{tr(m[1],L)} · {tr(m[2],L)} ({num(m[3],L)} {'сум' if L=='ru' else 'UZS'}/{tr(m[4],L)})"),
(r"(\d+) marta bepul tuzatish",lambda m,L:m[1]+(' бесплатные правки' if L=='ru' else ' free revisions')),
(r"(\d+) martagacha bepul tuzatish",lambda m,L:f'До {m[1]} бесплатных правок' if L=='ru' else f'Up to {m[1]} free revisions'),
(r"Oyiga kamida (\d+) ta: ([\d ]+) so'm",lambda m,L:f'Минимум {m[1]} в месяц: {num(m[2],L)} сум' if L=='ru' else f'At least {m[1]} a month: {num(m[2],L)} UZS'),
(r"(\d+) ta reels · ([\d ]+) tejaladi",lambda m,L:f'{m[1]} Reels · экономия {num(m[2],L)}' if L=='ru' else f'{m[1]} reels · save {num(m[2],L)}'),
(r"(\d+) ta reels",lambda m,L:m[1]+(' Reels' if L=='ru' else ' reels')),
(r"Epizoddan (\d+) ta qisqa reels",lambda m,L:f'{m[1]} коротких Reels из выпуска' if L=='ru' else f'{m[1]} short reels from the episode'),
(r"Tadbirdan (\d+) ta reels",lambda m,L:f'{m[1]} Reels с мероприятия' if L=='ru' else f'{m[1]} reels from the event'),
(r"Reels (\d+)",lambda m,L:m[0]),
(r"(.+): qilingan ishlar",lambda m,L:tr(m[1],L)+(': мои работы' if L=='ru' else ': selected work')),
(r": muallif (.+), litsenziya( Public domain,)?",lambda m,L:(': автор ' if L=='ru' else ': by ')+m[1]+(', лицензия' if L=='ru' else ', licence')+(m[2] or '')),
(r"CC BY.*",lambda m,L:m[0])]
def tr(s,L):
    k=nz(s)
    if k in D[L]:return D[L][k]
    if not re.search(r'[^\W\d_]',k):return num(s.strip(),L)
    if k.endswith(',') and nz(k[:-1]) in D[L]:return D[L][nz(k[:-1])]+','
    for r,f in P:
        m=re.fullmatch(r,k)
        if m:return f(m,L)
    if ' | ' in k:return ' | '.join(tr(x,L) for x in k.split(' | '))
    MISS.add(k);return s
ATT=re.compile(r'\b(alt|aria-label|placeholder|title|data-cap|data-l|data-tarif|value|content)="([^"]*)"')
def url(u,L):
    u=re.sub(r'^'+re.escape(B)+r'/(?=$|xizmatlar/)',f'{B}/{L}/',u)
    return re.sub(r'^/(?=$|[#?]|xizmatlar/|credits\.html)',f'/{L}/',u)
def tag(t,L):
    if re.match(r'<meta (?:name="(?:viewport|robots|theme-color|color-scheme|twitter:card)"|property="og:(?:type|image|image:width|image:height)")',t):return t
    if 'og:locale' in t:return t.replace('uz_UZ','ru_RU' if L=='ru' else 'en_US')
    if t.startswith('<html'):return t.replace('lang="uz"',f'lang="{L}"')
    def f(m):
        v=html.unescape(m[2])
        if v.startswith('http'):v=url(v,L)
        elif re.fullmatch(r'\d+',v) or not v or (m[1]=='data-l' and v in 'gr'):return m[0]
        elif m[1]=='content' and not re.search(r'[^\W\d_]{2}',v):return m[0]
        else:v=tr(v,L)
        return f'{m[1]}="{html.escape(v,quote=True)}"'
    t=ATT.sub(f,t)
    return re.sub(r'\bhref="([^"]*)"',lambda m:f'href="{url(m[1],L)}"',t) if not re.search(r'rel="(?:icon|apple)',t) else t
def ld(o,L,k=''):
    if isinstance(o,dict):return {a:ld(b,L,a) for a,b in o.items()}
    if isinstance(o,list):return [ld(x,L,k) for x in o]
    if isinstance(o,str):
        if k=='inLanguage':return L
        if k in('name','description','jobTitle','knowsAbout','alternateName'):return tr(o,L)
        if k in('url','item') :return url(o,L)
    return o
def svd(o,L):
    for d in o.values():
        for k in('t','g','l'):d[k]=tr(d[k],L)
        d['p']=[tr(x,L) for x in d['p']]
        for k in('h','v'):
            for x in d[k]:x[1]=tr(x[1],L);x[2]=tr(x[2],L) if x[2] else ''
        if 'o' in d:d['o']=[[tr(x,L),tr(y,L)] for x,y in d['o']]
    return o
def page(s,L):
    o=[];sk=None
    for t in re.split(r'(<!--.*?-->|<[^>]+>)',s,flags=re.S):
        if not t:continue
        if sk:
            if t==f'</{sk[0]}>':sk=None;o.append(t);continue
            if sk[1]:
                j=json.loads(t);j=svd(j,L) if 'svd' in sk[1] else ld(j,L);t=json.dumps(j,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
            o.append(t);continue
        if t[0]=='<':
            m=re.match(r'<(script|style)\b(.*)>',t,re.S)
            if m:sk=(m[1],m[2] if 'json' in m[2] else '')
            o.append(tag(t,L))
        elif t.strip() and t.strip()!='{{LN}}':
            x=html.escape(tr(html.unescape(t),L),quote=False)
            if L=='ru':x=re.sub(r'(?<![\w\u00a0-])([вВкКсСуУоОиИаАяЯ]|из|на|от|до|по|за|не) (?=[а-яёА-ЯЁA-Z«\d])',lambda m:m[1]+NB,x)
            a=t[:len(t)-len(t.lstrip())];z=t[len(t.rstrip()):]
            o.append(('' if x=='.' else a)+x+z)
        else:o.append(t)
    s=''.join(o)
    return s
# ---------- skriptlardagi matnlar
M='["yanvar","fevral","mart","aprel","may","iyun","iyul","avgust","sentabr","oktabr","noyabr","dekabr"]'
JS={'apple.js':[
('return +p[2]+"-"+MO[+p[1]-1]+", "+p[0]','return +p[2]+" "+MO[+p[1]-1]+" "+p[0]','return MO[+p[1]-1]+" "+ +p[2]+", "+p[0]'),
(M,'["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"]','["January","February","March","April","May","June","July","August","September","October","November","December"]'),
('(n<1e4?String(Math.floor(n/100)/10).replace(".",","):Math.floor(n/1e3))+" ming marta ko‘rilgan"','(n<1e4?String(Math.floor(n/100)/10).replace(".",","):Math.floor(n/1e3))+"\u00a0тыс. просмотров"','(n<1e4?String(Math.floor(n/100)/10):Math.floor(n/1e3))+"K views"'),
('aria-label="Video ${i+1}"','aria-label="Видео ${i+1}"','aria-label="Video ${i+1}"'),
("Assalomu alaykum! Saytingiz orqali buyurtma qoldirmoqchiman.","Здравствуйте! Хочу оставить заказ через ваш сайт.","Hello! I'd like to place an order through your website."),
("👤 Ism:","👤 Имя:","👤 Name:"),("📞 Aloqa:","📞 Контакт:","📞 Contact:"),("🎯 Maqsad:","🎯 Цель:","🎯 Service:"),("📦 Tarif:","📦 Тариф:","📦 Plan:"),("📅 Qachonga:","📅 К дате:","📅 Needed by:"),("💰 Byudjet:","💰 Бюджет:","💰 Budget:"),
('"Rahmat, arizangiz tayyor. "+s+" soniyadan keyin Telegram’ga o‘tamiz…"','"Спасибо, заявка готова. Telegram откроется через "+s+"\u00a0с…"','"Thank you, your request is ready. Opening Telegram in "+s+"…"'),
("Telegram ochilmoqda…","Открываем Telegram…","Opening Telegram…"),("Yuborilmoqda…","Отправляем…","Sending…"),
("Rahmat! Arizangiz qabul qilindi, tez orada bog‘lanaman.","Спасибо! Заявка принята, скоро свяжусь с вами.","Thank you! I've received your request and will be in touch soon."),
("Yuborib bo‘lmadi. Telegram orqali yozing: @Hojimuqonn","Не удалось отправить. Напишите в Telegram: @Hojimuqonn","Couldn't send it. Message me on Telegram: @Hojimuqonn"),
('"Narxlarni ko‘rish"','"Посмотреть цены"','"See pricing"'),('h.textContent="Ishlar"','h.textContent="Работы"','h.textContent="Work"')],
'sp.js':[],
'views2.js':[('+" marta ko‘rilgan"','+" просмотров"','+" views"'),
('n<1e4?String(Math.floor(n/100)/10).replace(".",",")+" ming":n<1e6?Math.floor(n/1e3)+" ming":String(Math.floor(n/1e5)/10).replace(".",",")+" mln"','n<1e4?String(Math.floor(n/100)/10).replace(".",",")+NB+"тыс.":n<1e6?Math.floor(n/1e3)+NB+"тыс.":String(Math.floor(n/1e5)/10).replace(".",",")+NB+"млн"','n<1e4?String(Math.floor(n/100)/10)+"K":n<1e6?Math.floor(n/1e3)+"K":String(Math.floor(n/1e5)/10)+"M"'),
('.replace(/,/g,NB)','.replace(/,/g,NB)','')]}
VR={}
for L in D:
    os.makedirs(G+f'assets/{L}',exist_ok=True)
    for f,R in JS.items():
        s=open(G+'assets/'+f,encoding='utf-8').read()
        for r in R:
            assert s.count(r[0])==1,(f,r[0],s.count(r[0]));s=s.replace(r[0],r[1 if L=='ru' else 2])
        if f=='apple.js': # forma qiymatlari sahifadagi bilan bir xil bo'lishi shart
            a,b=s.index('GM={'),s.index('const pick=');s=s[:a]+re.sub(r'"([^"]+)"',lambda m:json.dumps(tr(m[1],L),ensure_ascii=False),s[a:b])+s[b:]
            a=s.index('const X={');b=s.index('}',a);s=s[:a]+re.sub(r'(?<=:)"([^"]+)"',lambda m:json.dumps(tr(m[1],L),ensure_ascii=False),s[a:b])+s[b:]
        s=s.replace('"assets/','"/assets/').replace('url(assets/','url(/assets/')
        open(G+f'assets/{L}/{f}','w',encoding='utf-8').write(s);VR[L,f]=hashlib.md5(s.encode()).hexdigest()[:8]
# ---------- sahifalar
NM={'uz':("UZ","O‘zbekcha"),'ru':("RU","Русский"),'en':("EN","English")}
AR={'uz':'Til','ru':'Язык','en':'Language'}
def ln(p,L,base=''):return f'<div class="ln" role="group" aria-label="{AR[L]}">'+''.join(f'<a href="{base}/{"" if k=="uz" else k+"/"}{p}" hreflang="{k}" lang="{k}" title="{v[1]}"{" aria-current=page" if k==L else ""}>{v[0]}</a>' for k,v in NM.items())+'</div>'
def fin(s,p,L):
    s=s.replace('{{LN}}',ln(p,L))
    s=s.replace('og-4-uz.jpg',f'og-4-{L}.jpg')
    h=''.join(f'<link rel="alternate" hreflang="{k}" href="{B}/{"" if k in("uz","x-default") else k+"/"}{p}">\n' for k in('uz','ru','en','x-default'))
    return re.sub(r'(<link rel="canonical"[^>]*>\n)',lambda m:m[1]+h,s,count=1)
if __name__=='__main__':
    n=0
    for f in ['index.html','credits.html']+sorted(os.path.relpath(x,G) for x in glob.glob(G+'xizmatlar/*/index.html')):
        s=open(G+f,encoding='utf-8').read();p=re.sub(r'index\.html$','',f)
        for L in D:
            t=fin(page(s,L),p,L)
            for j in JS:t=re.sub(r'/assets/'+re.escape(j)+r'\?v=\w+',f'/assets/{L}/{j}?v={VR[L,j]}',t)
            os.makedirs(os.path.dirname(G+f'{L}/{f}'),exist_ok=True);open(G+f'{L}/{f}','w',encoding='utf-8').write(t);n+=1
        if f!='credits.html':open(G+f,'w',encoding='utf-8').write(fin(s,p,'uz'))
    if MISS:raise SystemExit("Lug'atda yo'q (tools/site/i18n.tsv ga qo'shing):\n"+'\n'.join(sorted(MISS)))
    print('ru, en:',n,'sahifa')
