#!/usr/bin/env python3
"""Xizmat sahifalarini (xizmatlar/<slug>/index.html) va sitemap.xml ni yaratadi.
Ishlatish: python3 tools/build_services.py
Videolar qo'shish: VIDEOS ichida kerakli xizmatga ("YouTube ID", boshlanish_soniyasi, "Sarlavha") qo'shing."""
import html, json, os, re
BASE = "https://nodatiy.com"
NAME = "Hojimuqon Xalilov Vahobjon o'g'li"
LASTMOD = "2026-12-25"
SERVICES = [
 ("podcast-production","Podcast production","Podcast production","Siz suhbatlashasiz, tayyor epizodni men topshiraman.",
  "Siz mehmon bilan suhbatga e’tibor qarating. Syomka, ovoz va montaj menda, sizga tayyor epizod topshiraman.",
  ["Ko'p kamerali syomka","Toza ovoz","Yorug'lik","Montaj","YouTube'ga chiqarish"]),
 ("youtube-kontent","YouTube kontent","YouTube kanal uchun video","Kanalga vaqtingiz yetmasa, uni men yuritaman.",
  "Kanalga vaqtingiz yetmasa, bu ishni menga topshiring: bitta video ham tayyorlayman, podkast va kanalingizni to‘liq ham yuritaman.",
  ["Kanalni to'liq yuritish","Intervyu va suhbatlar","Montaj","Nashr qilish"]),
 ("reels-short-form","Reels va short-form","Reels va short-form","Bitta suhbatingizdan bir nechta qisqa video chiqadi.",
  "Bitta podkast yoki suhbatdan Reels va Shorts uchun bir nechta qisqa video chiqaraman. Har safar yangi syomka qilishingiz shart emas.",
  ["Qisqa videolar","Vertikal format","Tez montaj","Ijtimoiy tarmoqlar uchun"]),
 ("tadbir-syomkasi","Tadbir syomkasi","Tadbir yoki safar syomkasi","Tadbir bir kunda o‘tadi, videosi uzoq xizmat qiladi.",
  "Konferensiya, uchrashuv yoki yopiq tadbiringizni suratga olaman. Tadbir o‘tib ketadi, videosini esa keyingisiga taklif qilishda ham ishlatasiz.",
  ["Konferensiya va uchrashuvlar","Yopiq tadbirlar","Syomka va montaj"]),
 ("travel-event-video","Travel va event video","Tadbir yoki safar syomkasi","Safardagi jonli lahzalar brendingiz uchun kontent bo‘ladi.",
  "Safar, ekspeditsiya va ko‘p kunlik tadbirlarda siz bilan birga yuraman. Siz safardan zavqlanasiz, jonli lahzalar esa brendingiz uchun video bo‘lib qoladi.",
  ["Safar va ekspeditsiyalar","Ko'p kunlik syomka","Emotsiyaga boy montaj"]),
 ("online-kurs-kontenti","Online kurs kontenti","Online kurs kontenti","Darsingiz o‘quvchiga tushunarli yetib boradi.",
  "Siz dars berasiz, men uni toza ovozli va tushunarli kurs videosiga aylantiraman.",
  ["Dars syomkasi","Toza ovoz va tasvir","Tushunarli montaj"]),
]
# slug -> [("YouTube ID", boshlanish_soniyasi, "Sarlavha (ixtiyoriy)"), ...]
VIDEOS = {s[0]: [] for s in SERVICES}
VIDEOS["reels-short-form"] = [  # Shorts ID, 0, sarlavha (muqova: assets/reels/<ID>.webp)
    ('MG7dX3oIPIw', 0, 'Trend kreativ video'),
    ('Q0XDRWfl53Q', 0, "Fikr yetakchilari tog' safari"),
    ('6u85-6hBKw8', 0, 'Habibullo Sadullayev | Fikr yetakchilari'),
    ('rcuNMoPYFzE', 0, 'Instagram Reels'),
    ('Of_h9_sIgqA', 0, 'Promo Reels video'),
    ('NfDzzGq8DSA', 0, 'Fikr yetakchilari Nonushta tadbiri'),
    ('dd6frqlIVOk', 0, 'Instagram Reels | Hojimurod Bakirov'),
    ('qoZgty7zj3k', 0, 'Reels | Hojimurod Bakirov'),
    ('5S9v-RQnA9Y', 0, 'Reels | Hojimurod Bakirov'),
    ('k2mtu2Mzdis', 0, 'Reels | Hojimurod Bakirov'),
]
VIDEOS["tadbir-syomkasi"] = [("NfDzzGq8DSA",0,"Fikr yetakchilari Nonushta tadbiri")]
VIDEOS["travel-event-video"] = [("bsPky9leQ3o",0,"Dadam bilan unutilmas safar: Turkiya"),("Q0XDRWfl53Q",0,"Fikr yetakchilari tog' safari")]
VIDEOS["youtube-kontent"] = [  # vaqt belgisi 0 bo'lsa video boshidan ochiladi
    ('EjyTJu69bEI', 0, "Quruvchilar yo'l qo'yadigan eng katta xato: Necha kvadratli uylar TEZROQ sotiladi?"),
    ('56MgY3AdyxY', 0, 'Sayohat uchun nega aynan Yevropa?'),
    ('GQxH5K4hQxQ', 0, "Gumanoid robotlar, AI startap, Logistika, Biznes ta'lim | Akmal Paiziev  #Dayjest"),
    ('RIca_MOMgrA', 0, "Dangasallik aslida yo'qmi? | Soatov Mirjalol"),
    ('9qGSB5K0Mgw', 0, 'Diqqatingiz o‘g‘irlanmoqda, iltimos ehtiyot bo‘ling!'),
    ('JcXFes2h7rs', 0, 'IELTS WRITING BALLIMNI 6.0 DAN 8.0 GA KO’TARGAN 5 QADAM'),
    ('XcRwFlRFBjs', 0, 'Premiere Pro: Montajni osonlashtiradigan 7 ta yashirin plagin'),
    ('bsPky9leQ3o', 0, 'DADAM BILAN UNUTILMAS SAFAR: BOZTEPE, AYASOFYA, SÜMELA, VARVARA, AYDER, GANITA VA DOLMABAHÇE'),
    ('7SUu1xocusE', 0, "Bunga e'tibor bermasangiz, kanalingiz barbod bo'ladi!"),
]
VIDEOS["podcast-production"] = [
    ('Rlbwutwm6vs', 0, 'Nega mehmonlarga savollarni oldindan bermaymiz? | 3 yillik sarhisob'),
    ('7XyOs1r5JRU', 0, "Bitta YouTube kanaldan 55 000 $: Amerika YouTube'idan pul qanday topiladi? | Oybek Bozorov"),
    ('kdo2nD-fYWw', 0, "Noldan boshlab top-IT menejer bo'lish sirlari | Shavkat Karimov"),
    ('QUCKsQlBOEs', 0, "Jadidlar G'arb loyihasimi yoki millat qahramonlari? | Maksud Askarov"),
    ('fH5wDjrCsBI', 0, 'Genofondimiz xavf ostidami? Olima ogohlantiradi | Shahlo Turdikulova'),
    ('wyULmvkAKmo', 17, "KOFIRLAR, TASHQI KUCH, MAZHAB MONOPOLIYASI, DINIY TA'LIM, G'ARB, KONSPIROLOGIYA – ABROR MUXTOR ALIY"),
    ('_KWBw6mrXLU', 4, "O'zbek parlamentiga ishonch, Prezident hokimiyati, Energetika islohoti, Ta'lim, Tramp siyosati"),
    ('L2YAq8itUDM', 7256, 'Taqdirga iymon keltirish, Radikalizm, Zamonaviy hayot va xilma-xil fikrlik!'),
    ('VRlKZz98wOs', 744, 'Genetik Pasport: Farzandingiz kelajagini DNK orqali bilish mumkinmi?'),
    ('zWl2hJdDJss', 3357, 'Ramazon Temirov: Jangchi uchun eng qiyin sinov nima?'),
    ('WWQlabnxy6Q', 8, 'Muvaffaqiyat formulasi: Eng yosh (male) IELTS 9.0 sohibi bilan ochiq suhbat'),
    ('gV_9UrX5TlU', 2, "Shaxsiy brendni boshlash yo'llari ko'p, lekin qaysi biridan yurish kerak? | G'anisher Otaboyev"),
    ('rUyQ7KiMm3U', 5, "18-25 yosh bo'lsangiz - millionlarni topishga kech emas!"),
    ('PuxD8ThC3-U', 3230, 'Saroy masxarabozlari, Mirshakardan xafa bo‘lgan tadbirkor, Din kulgiga qarshimi?'),
    ('fCoziXAD0R8', 1199, 'Coworkinglar qanday pul ishlaydi? C-Space asoschisi bilan biznes model va real tajriba haqida suhbat'),
    ('OkjI1S8FAjg', 33, 'Andijon voqealari (2005), Toshkentdagi boylar, xususiy qamoqxona, parlament tirikmi?'),
    ('Q2b0D1yhV3s', 86, 'Har bir O‘zbek ko‘rishi shart bo‘lgan kino! Sarvar Karimov'),
    ('OdDpfLR6Ye8', 23, "Tadbirkorlik falsafasi, rivojlanish yo'li, milliy o'zlik harakati! | Abdukarim Mirzayev"),
    ('n8q4ax1RA_c', 3326, "Maktab inqirozi, so'z erkinligi ahvoli va sun'iy intellekt bilan kelajak | Azam Qahramoniy"),
    ('E3a5dKLMewE', 17, "Dinlar urushga sabab bo'ladimi? Xayrulla Umarov bilan suhbat"),
]
# --- Yangi podkastlar qo'shish: takrorlar avtomatik o'tkazib yuboriladi (ID bo'yicha) ---
def _add(slug, items):
    have = {v[0] for v in VIDEOS[slug]}
    for v in items:
        if v[0] in have: print("  takror, o'tkazib yuborildi:", slug, v[0]); continue
        VIDEOS[slug].append(tuple(v)); have.add(v[0])
_add("podcast-production", [
    ('RciFFb9RtkQ', 1107, 'Biznes yuragida "o\'ti" borlar uchun: Risk, sabr va soch oqartirgan yirik muvaffaqiyatlar'),
    ('FZx6YiuLp7Y', 3, "O'zbekiston Oligarxiya yo'lini tanladimi? | Mukhammadali Makhmudov"),
    ('PgyNt4Mb2DE', 4212, "O'zbeklar sayohat qilishdan qo'rqadimi? | Sayohatchi Abu"),
    ('N1AdXXN-zCE', 3722, "Qadimgi topilmalar, O'zbek olimlarining og'ir kunlari"),
    ('gYOwngFjnno', 20, "Davlat korxonalari, Xitoylik o'yinchilar, JSTdagi do'st va raqobatchilar!"),
    ('kOwPmiT4dQw', 12, 'Tahlil | Anomal qish, Xato g‘oyalarga ergashish, sifatli ta’limsiz kelajak yo‘q! Botir Qobilov'),
    ('qelDz0UYPpA', 2185, 'Kelajak kasblari, AES qurilishi, Amerikada startap qurish yo‘li - Nodir Ruzmatov'),
    ('iEyfz_eXchE', 64, "Sovet Ittifoqi nega san'atga kuchli e'tibor qaratgan?"),
    ('ragHFo6dwK0', 2, 'O’zbek StartUplarini xorij gigantlariga sotish xavflimi? (Yandex, TBC, Google)'),
    ('uVZgl1iFdJ4', 619, "So'z erkinligi qay ahvolda (148-o'rin)?, saroy jurnalistlari, ishlamayotgan davlat kanallari, Ta'lim"),
    ('nUfkmsByIgs', 439, 'Aholi ko‘payishi, tashqi qarz, maslahatsiz qonunlar, ko‘zi ochilmagan hokimlar - Barnogul Sanqulova'),
    ('QWfff35EYRw', 434, 'Kouching uchun qarshi qonun, $100 minglik mijozlar, Infobiznes va infosiganlik, Boylarning muammosi'),
    ('u82HysnDW08', 5, 'Shuhrat Rasul AES, xususiylashtirish, davlat banklari, qutblashish, demokratiya inqirozi haqida'),
    ('Da-Iud4vsfA', 1153, 'Neyropsixolog Zarifboy Ibodullayev: Xususiy tibbiyot, depressiya va bolalar tarbiyasi haqida.'),
    ('h6amSSTmku8', 2604, "Sun'iy intellekt, Amazon ichki sirlari va tarqoq o‘zbek diasporasi haqida"),
    ('RUYTsHTKGEw', 3625, "Soliq, sud tizimi, 1 million dasturchi, Road24, sun'iy intellekt, startaperlar va xitoylashuv haqida"),
    ('QfdubUcQuTU', 3038, '“Demokratiyaga kurash bilan erishiladi” | Demokratiyaga tayyor emasmiz(mi?)'),
    ('fL2Mre6yrms', 6, "Shaxmat kuchi, tarbiyaga oid oltin gaplar, farzand va ota-ona muloqoti  - murabbiy Alisher Mo'minov"),
    ('M8DKzxjeyjI', 3175, 'Milliy ong, dekolonizatsiya, totalitar tuzum, oila, mafkura - antropolog Ziyoda Rasulova'),
    ('7hlHY5Ar1xg', 85, '1-mavsum yakuni: Yutuqlar, qiyinchiliklar va yangi formatlar taqdimoti'),
    ('tS5p0adKiYU', 1569, 'SIZ BILMAGAN SOLIQ "SXEMA"LARI, "OBNALCHI"LAR VA XALQNI ALDASH - Murod Muhammedjanov'),
    ('tTLAKXHKyAk', 51, 'Banklar faoliyati, Xususiylashtirish siyosati, Denominatsiya, JST haqida, Sanoatlashtirish'),
    ('jtRSrBAtVww', 11, 'Rossiya va Xitoydan qochayotgan milliarderlar, Elon Musk Oq uyda, Nasiya savdo va marketpleyslar'),
    ('kFv9tkds9N4', 92, 'Diplomsiz psixologlar tuzogʻi, Z avlod bilan konflikt, Davlat boshqaruvini psixologiyamizga ta’siri'),
    ('psbARFkftDU', 143, 'Sxemachi tadbirkorlar, Moliyaviy savodxonlik, Xitoylik investorlar kutuvi, Dividend yechish siyosati'),
    ('w2ixrPp_Vsg', 26, 'Jaydari biznesdan korporatsiyagacha, Biznes kouchlar, Tajribasiz konsultantlar, McKinsey keyslari'),
    ('b6DqPCHiNDc', 7, 'Mahsulotlar nega sotilmayapti? | Eksport mutaxassisi bilan podkast'),
    ('hsIdlpoJuCY', 44, 'Ayollar sporti, Amerikadagi imkoniyatlar, Olimpiya darajasidagi murabbiylar, O’qish yoki sport?'),
    ('EWH5F5RCzxc', 2703, 'Parlament uchun trening, Katta qarzlarni xavflari, Yaqin Sharqdagi voqealar - Behzod Hoshimov'),
    ('rKYF5EFSg-A', 911, "Rossiyadagi biznes holat, Davlat va tadbirkor, Oilaviy biznes, O'zbek tadbirkorlari muammosi - FYP14"),
    ('WIAzh8B3JOI', 0, "Ta'limdagi monopolistlar, Davlat yoki xususiy ta'lim, Samarasiz islohotlar - Bahodir G'aniyev"),
    ('3LBJcPqO_S0', 0, 'Dollar kursi kontroli, Konvertatsiya, Monopolistlar foydasi, Iqtisodiyotdagi xavf-xatarlar - FYP'),
    ('P2RaHBB_9rU', 3982, 'Qurilishda "Маржа" tushishi, Biznes va hayot balansi, Farzand tarbiyasi va ta\'limi - Murod Nazarov'),
])
# har bir sahifada bir xil video ikki marta chiqmasligi uchun yakuniy tekshiruv
for _sl in VIDEOS:
    _seen=set(); _clean=[]
    for _v in VIDEOS[_sl]:
        if _v[0] in _seen: print("  takror olib tashlandi:",_sl,_v[0]); continue
        _seen.add(_v[0]); _clean.append(_v)
    VIDEOS[_sl]=_clean

# Xizmat sahifalari va bosh sahifa: tools/site/build.py (avval shu fayl emas, o'sha ishga tushiriladi).
# DATA-END
VERTICAL = {"reels-short-form"}
urls=[(BASE+"/","1.0",True)]+[(f"{BASE}/xizmatlar/{s[0]}/","0.8",False) for s in SERVICES]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u,p,img in [(u.replace(BASE+"/",f"{BASE}/{l}",1),p,i) for l in("","ru/","en/") for u,p,i in urls]:
    _r=re.sub(r"^(?:ru|en)/","",u[len(BASE)+1:])
    sm+=f'  <url>\n    <loc>{u}</loc>\n'+"".join(f'    <xhtml:link rel="alternate" hreflang="{k}" href="{BASE}/{l}{_r}"/>\n' for k,l in(("uz",""),("ru","ru/"),("en","en/"),("x-default","")))+f'    <lastmod>{LASTMOD}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n'+(f'    <image:image><image:loc>{BASE}/assets/og-4-uz.jpg</image:loc></image:image>\n' if img else '')+'  </url>\n'
open("sitemap.xml","w").write(sm+'</urlset>\n'); print("Yaratildi:",len(SERVICES),"sahifa + sitemap")


# ---------------- AI va agentlar uchun matnli fayllar: llms.txt, llms-full.txt ----------------
# Diqqat: quyidagi matnlar saytdagi ma'lumotlar bilan bir xil bo'lishi kerak (index.html).
def _vurl(slug,v):
    if os.path.exists(f"assets/reels/{v[0]}.webp"): return f"https://www.youtube.com/shorts/{v[0]}"
    return f"https://www.youtube.com/watch?v={v[0]}"+(f"&t={v[1]}s" if v[1] else "")
PHONE="+998 20 011 91 81"; TG="https://t.me/Hojimuqonn"; IG="https://www.instagram.com/nodatiy/"; YT="https://www.youtube.com/@nodatiy"
SUM_UZ="Hojimuqon (Nodatiy) — O'zbekistondagi videograf va montajchi. Bizneslar va ekspertlar uchun podcast va YouTube production qiladi: syomka, ovoz, yorug'lik, montaj va nashr. 3+ yillik tajriba, 50+ professional podkast."
SUM_EN="English: Hojimuqon (Nodatiy) is a videographer and video editor in Uzbekistan. He produces podcasts and YouTube content for businesses and experts: filming, sound, lighting, editing and publishing."
SUM_RU="Русский: Hojimuqon (Nodatiy) — видеограф и монтажёр из Узбекистана. Делает продакшн подкастов и YouTube-контента для бизнеса и экспертов: съёмка, звук, свет, монтаж и публикация."
short=f"# Nodatiy — {NAME}\n\n> {SUM_UZ}\n\n{SUM_EN}\n{SUM_RU}\n\nSayt tillari: o'zbek (asosiy, lotin yozuvi), ruscha {BASE}/ru/ , inglizcha {BASE}/en/. Rasmiy sayt: {BASE}/\n\n## Sahifalar\n- [Bosh sahifa]({BASE}/): xizmatlar, qilingan ishlar, loyihalar, texnika, buyurtma formasi\n"
short+="\n## Xizmatlar\n"+"".join(f"- [{t}]({BASE}/xizmatlar/{sl}/): {sh}\n" for sl,t,g,sh,ld_,pt in SERVICES)
short+=f"\n## Aloqa\n- Telegram: {TG}\n- Instagram: {IG}\n- YouTube: {YT}\n- Telefon: {PHONE}\n- Buyurtma formasi: {BASE}/#buyurtma\n\n## Optional\n- [To'liq tavsif (barcha ma'lumot bir faylda)]({BASE}/llms-full.txt)\n- [Sitemap]({BASE}/sitemap.xml)\n"
open("llms.txt","w").write(short)
full=f"# Nodatiy — {NAME} (to'liq tavsif)\n\n> {SUM_UZ}\n\n{SUM_EN}\n{SUM_RU}\n\nRasmiy sayt: {BASE}/ . Sayt tillari: o'zbek (asosiy, lotin yozuvi), ruscha {BASE}/ru/ , inglizcha {BASE}/en/. Yangilangan: {LASTMOD}.\n"
full+=f"""
## Kim bu?
{NAME} (Hojimuqon, brend: Nodatiy) — videograf va montajchi. Yo'lini PDP Academy'da stajyorlikdan boshlagan, keyin to'qqiz oy shu yerda o'quv darslari, intervyu va tadbirlarni suratga olgan. Hozir Fikr Yetakchilari va Soha Vakili podcast kabi loyihalarda ishlaydi. Vizual va audio sifatiga alohida e'tibor beradi. Texnik ijro bilan cheklanmaydi: opening, montaj va umumiy kontent yechimlari bo'yicha maslahat ham beradi.

## Raqamlar (saytdagi ma'lumot)
- 3+ yil tajriba
- 50+ professional podkast
- ~20 tadbirkor bilan safarlarda syomka
- Saytdagi YouTube videolarning umumiy ko'rilishi: 3 mln+ (sayt buni YouTube'dan jonli hisoblab turadi)

## Suratga olingan shaxslar (saytdagi ro'yxat)
Podcast va intervyularni suratga olgan: Abdukarim Mirzayev, Ramazon Temirov, Abror Muxtor Aliy, Mirshakar Fayzulloyev, Sarvar Karimov, Hikmat Abdurahmonov, Laziz Adhamov, Hasanxon Yahyo Abdulmajid domla.

## Ishlangan loyihalar
PDP Academy, Fikr Yetakchilari, Soha Vakili podcast, ABC Consult, FinSchool, USAT University, TEAM University, Triple Talks, TUT Market.

## Texnika
- Kameralar: Sony FX3, Sony FX30, Sony A7 IV, Sony A7 III, Sony A7S III
- Dasturlar: Adobe Premiere Pro, DaVinci Resolve, Adobe After Effects, Claude, ChatGPT

## Xizmatlar va qilingan ishlar
"""
for sl,t,g,sh,ld_,pt in SERVICES:
    full+=f"\n### {t}\nSahifa: {BASE}/xizmatlar/{sl}/\n{ld_}\nNimalar kiradi: {', '.join(pt)}.\n"
    vs=VIDEOS.get(sl,[])
    if vs:
        full+="Qilingan ishlar (YouTube):\n"+"".join(f"- [{(v[2] if len(v)>2 and v[2] else t)}]({_vurl(sl,v)})\n" for v in vs)
    else:
        full+="Bu bo'limdagi ishlar tez orada qo'shiladi.\n"
_T=json.load(open("assets/tariflar.json",encoding="utf-8"));_f=lambda n:f"{n:,}".replace(","," ")
full+="\n## Narxlar (so'mda)\n"
for p_ in _T["paketlar"]:
    full+=f"\n### {p_['nomi']}\n{p_['izoh']}\n"+"".join(f"- {t_['nomi']}: {_f(t_['narx'])} so'm / {p_['birlik']}. {'; '.join(t_['ichida'])}.\n" for t_ in p_["tariflar"])
full+=f"""
## Buyurtma berish va aloqa
- Buyurtma formasi: {BASE}/#buyurtma (maydonlar: ism, aloqa, maqsad, qachonga kerak, byudjet)
- Telegram: {TG}
- Instagram: {IG}
- YouTube kanal: {YT}
- Telefon: {PHONE}

## Savol-javob
**Hojimuqon kim?** O'zbekistondagi videograf va montajchi; podcast va YouTube production bilan shug'ullanadi.

**Qanday xizmatlar bor?** Podcast production, YouTube kontent, Reels va short-form, tadbir syomkasi, travel va event video, online kurs kontenti.

**Qaysi texnikada ishlaydi?** Sony FX3, FX30, A7 IV, A7 III, A7S III kameralari; Adobe Premiere Pro, DaVinci Resolve va Adobe After Effects dasturlari.

**Qaysi loyihalarda ishlagan?** PDP Academy, Fikr Yetakchilari, Soha Vakili podcast, ABC Consult, FinSchool, USAT University, TEAM University, Triple Talks, TUT Market.

**Qanday buyurtma beraman yoki bog'lanaman?** {BASE}/#buyurtma formasi, Telegram ({TG}), Instagram ({IG}) yoki telefon ({PHONE}) orqali.
"""
open("llms-full.txt","w").write(full)
print("llms.txt:",len(short),"belgi | llms-full.txt:",len(full),"belgi")


# ---------------- /api/views uchun ruxsat etilgan video ID lar ----------------
_home=re.findall(r'data-id="([\w-]{11})"',open("index.html").read())
_ids=[]
for _l in list(VIDEOS.values())+[[(m,) for m in _home]]:
    for _v in _l:
        if _v[0] not in _ids: _ids.append(_v[0])
os.makedirs("functions/api",exist_ok=True)
open("functions/api/_ids.js","w").write("// Avtomatik yaratiladi (tools/build_services.py). Faqat shu videolar uchun ko'rilish soni so'raladi.\nexport const ALLOWED = "+json.dumps(_ids)+";\n")
print("functions/api/_ids.js:",len(_ids),"ta video ID")
