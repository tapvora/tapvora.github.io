#!/usr/bin/env python3
"""Tapvora site generator. Edit games.json / news.json / text.py, then run:  python3 _src/build.py
Writes only its own pages. Never touches privacy.html, app-ads.txt, sw.js, studio/ or the game folders."""
import json,html,re,hashlib,pathlib,datetime,urllib.parse
from text import T,STEPS,G,FAQ,TOOLS,MONTHS
SRC=pathlib.Path(__file__).parent;OUT=SRC.parent
BASE="https://tapvora.github.io";LANGS=["uz","ru","en"]
def uz(s):  # correct Uzbek letters: oʻ gʻ and tutuq belgisi ʼ
    s=re.sub(r"([oOgG])'",r"\1ʻ",s);return re.sub(r"(?<=\w)'(?=\w)","ʼ",s)
def fix(o):
    if isinstance(o,dict): return {k:(deep(v) if k=="uz" else fix(v)) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [fix(v) for v in o]
    return o
def deep(o): return uz(o) if isinstance(o,str) else [deep(v) for v in o]
T,STEPS,G,FAQ=fix(T),fix(STEPS),fix(G),fix(FAQ)
ALL=fix(json.loads((SRC/"games.json").read_text()));GAMES=[g for g in ALL if not g.get("teaser")];TEASER=[g for g in ALL if g.get("teaser")]
NEWS=sorted(fix(json.loads((SRC/"news.json").read_text())),key=lambda n:n["date"],reverse=True)
TG="https://t.me/tapvora_admin"
SOC=[("telegram","Telegram","https://t.me/tapvoragames"),("youtube","YouTube","https://www.youtube.com/@tapvoragames"),("instagram","Instagram","https://www.instagram.com/tapvoragames"),("x","X","https://x.com/tapvoragames")]
MAIL="tapvora.games@gmail.com"
e=html.escape
def ver(p): return p+"?v="+hashlib.md5((OUT/p.lstrip("/")).read_bytes()).hexdigest()[:8]
ICONS=json.loads((SRC/"icons.json").read_text())
def ic(n,c="ic"):
    return f'<svg class="{c}{" b" if n.startswith("b-") else ""}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'
WORD='<svg class="word" viewBox="-2 -2 640 104" aria-hidden="true">'+(SRC/"wordmark.txt").read_text()+'</svg>'
def url(l,p): return ("" if l=="uz" else "/"+l)+"/"+("" if p=="index.html" else p)
def date(l,d):
    y,m,x=map(int,d.split("-"));mo=MONTHS[l][m-1]
    return f"{y}-yil {x}-{mo}" if l=="uz" else (f"{x} {mo} {y}" if l=="ru" else f"{mo} {x}, {y}")
def ext(u): return f'href="{e(u)}" target="_blank" rel="noopener"'
def lines(s): return "".join(f'<span class="ln"><span>{e(x)}</span></span> ' for x in s)
NAV=[("games","games.html"),("services","services.html"),("about","about.html"),("news","news.html"),("contact","contact.html")]
PAGES=[]

def page(l,path,title,desc,body,og="home",ld=None,nav="",noindex=False,cls="",planet=False,otype="website"):
    t=lambda k:e(T[k][l]);home=url(l,"index.html")
    links="".join(f'<a href="{url(l,p)}"{" aria-current=page" if nav==k else ""}>{t(k)}</a>' for k,p in NAV)
    alt=lambda x:url(x,"index.html" if noindex else path)
    langs="".join(f'<a href="{alt(x)}" lang="{x}" hreflang="{x}" data-lang="{x}"{" aria-current=true" if x==l else ""}>{x.upper()}</a>' for x in LANGS)
    img=f"{BASE}/assets/og/{og}-{l}.jpg"
    seo='<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{BASE}{url(l,path)}">'+"".join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{url(x,path)}">' for x in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("uz",path)}">'
    ldj=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("<",chr(92)+"u003c")}</script>' if ld else ""
    font="manrope-cyr" if l=="ru" else "sg"
    h=f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><meta name="theme-color" content="#080B14"><meta name="color-scheme" content="dark">
{seo}
<meta property="og:type" content="{otype}"><meta property="og:site_name" content="Tapvora"><meta property="og:locale" content="{dict(uz="uz_UZ",ru="ru_RU",en="en_US")[l]}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE}{url(l,path)}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@tapvoragames"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" type="image/svg+xml" href="/assets/logo.svg"><link rel="apple-touch-icon" href="/assets/icon-180.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/{font}.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/{"inter-cyr" if l=="ru" else "inter"}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver("/assets/site.css")}">
<script>document.documentElement.classList.add("js")</script>
{ldj}
</head>
<body class="{cls}">
<a class="skip" href="#main">{t("skip")}</a>
<header class="top" id="top"><div class="wrap bar">
<a class="brand" href="{home}" aria-label="Tapvora, {t("home")}"><img src="/assets/mark.svg" width="44" height="36" alt="">{WORD}</a>
<nav id="nav" aria-label="{t("nav")}">{links}</nav>
<div class="langs" role="group" aria-label="{t("lang")}">{langs}</div>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t("menu")}"><i></i><i></i></button>
</div></header>
<main id="main">
'''
    f=f'''
</main>
<footer class="foot"><div class="wrap">
<div class="cols"><div class="fb"><a class="brand" href="{home}" aria-label="Tapvora"><img src="/assets/mark.svg" width="44" height="36" alt="" loading="lazy">{WORD}</a><p>{t("footL")}</p></div>
<div><h2>{t("nav")}</h2>{"".join(f'<a href="{url(l,p)}">{t(k)}</a>' for k,p in NAV)}</div>
<div><h2>{t("social")}</h2>{"".join(f'<a {ext(u)}>{ic("b-"+k)}{n}</a>' for k,n,u in SOC)}</div>
<div><h2>{t("contact")}</h2><a {ext(TG)}>{ic("send")}@tapvora_admin</a><a href="mailto:{MAIL}">{ic("mail")}{MAIL}</a></div></div>
<div class="base"><span>© {datetime.date.today().year} Tapvora</span><a href="/privacy.html#{l}">{t("privacy")}</a></div>
</div></footer>
{f'<script src="{ver("/assets/planet.js")}" defer></script>' if planet else ''}<script src="{ver("/assets/site.js")}" defer></script>
</body>
</html>
'''
    d=OUT/("" if l=="uz" else l)/path;d.parent.mkdir(parents=True,exist_ok=True);d.write_text(h+body+f)
    if not noindex and l=="uz": PAGES.append(path)

def art(g,cls="art",eager=False,sizes="100vw"):
    s=g["slug"];b=f"/assets/games/{s}"
    return f'<img class="{cls}" src="{b}-1280.jpg" srcset="{b}-640.jpg 640w, {b}-1280.jpg 1280w, {b}.jpg 1920w" sizes="{sizes}" width="1920" height="1080" alt="" style="object-position:{g["focus"]}"{" fetchpriority=high" if eager else " loading=lazy"} decoding="async">'
def logo(g,lazy=True):
    vb=re.search(r'viewBox="([\d.\- ]+)"',(OUT/f"assets/games/{g['slug']}.svg").read_text()).group(1).split()
    return f'<img class="glogo" src="{ver("/assets/games/"+g["slug"]+".svg")}" width="{round(float(vb[2]))}" height="{round(float(vb[3]))}" alt="{e(g["title"])}"{" loading=lazy" if lazy else ""}>'
def chips(g,l):
    t=lambda k:e(T[k][l]);return f'<ul class="chips"><li>{t(g["genre"])}</li>'+"".join(f"<li>{p}</li>" for p in g["platforms"])+(f'<li class="gp">{t("gpSoon")}</li>' if g["googlePlaySoon"] and not g["googlePlayUrl"] else "")+'</ul>'
def buttons(g,l,more=True):
    t=lambda k:e(T[k][l]);o=""
    if g["playUrl"]: o+=f'<a class="btn p" href="{g["playUrl"]}">{ic("play")}{t("play")}</a>'
    if g["googlePlayUrl"]: o+=f'<a class="btn o" {ext(g["googlePlayUrl"])}>Google Play</a>'
    if more: o+=f'<a class="btn o" href="{url(l,"game/"+g["slug"]+".html")}">{t("details")}</a>'
    return f'<div class="btns">{o}</div>'
def world(g,l,i):
    return f'''<article class="world" style="--i:{i};--ac:{g["accent"]}">{art(g,sizes="(min-width:1280px) 1240px, 100vw")}<div class="veil"></div>
<div class="wc"><h3>{logo(g)}</h3><p>{e(g["short"][l])}</p>{chips(g,l)}{buttons(g,l)}</div></article>'''
def mystery(g,l,i,tag="h3"):
    t=lambda k:e(T[k][l])
    return f'''<article class="world mystery" style="--i:{i}"><div class="ecl" aria-hidden="true"><i class="cor"></i><i class="cor c2"></i><i class="disc"></i><i class="bead"></i></div>
<div class="wc"><ul class="chips"><li class="gp">{t("inwork")}</li></ul><{tag} class="mt">{e(g["title"][l])}</{tag}><p>{e(g["description"][l])}</p><div class="btns"><a class="btn o" {ext(SOC[0][2])}>{ic("b-telegram")}{t("follow")}</a></div></div></article>'''
ORB='<svg class="orb" viewBox="0 0 700 460" aria-hidden="true"><defs><linearGradient id="og" x1="0" x2="1"><stop stop-color="#42E8D5" stop-opacity="0"/><stop offset=".5" stop-color="#42E8D5"/><stop offset="1" stop-color="#8565FF" stop-opacity=".1"/></linearGradient><radialGradient id="os" cx=".3" cy=".28"><stop stop-color="#3FE0D0"/><stop offset="1" stop-color="#5B3FD0"/></radialGradient></defs><g fill="none" stroke="url(#og)" transform="rotate(-18 380 230)"><ellipse cx="380" cy="230" rx="150" ry="48"/><ellipse cx="380" cy="230" rx="230" ry="78" opacity=".7"/><ellipse cx="380" cy="230" rx="320" ry="112" opacity=".45"/></g><circle cx="380" cy="230" r="58" fill="url(#os)"/><g transform="rotate(-18 380 230)"><path d="M230 230a150 48 0 0 0 300 0" fill="none" stroke="#EAFBFF" stroke-width="3"/><circle class="o1" r="7" fill="#F5F7FF"/><circle class="o2" r="10" fill="#8565FF"/><circle class="o3" r="5" fill="#42E8D5"/></g></svg>'
def phead(title,sub,extra=""):
    return f'<section class="phead">{ORB}<div class="wrap"><h1>{lines([title])}</h1><p class="lead">{e(sub)}</p>{extra}</div></section>'
def cta(l):
    t=lambda k:e(T[k][l])
    return f'<section class="wrap"><div class="cta" data-r><div><h2>{t("ctaT")}</h2><p>{t("ctaP")}</p></div><a class="btn p big" href="{url(l,"contact.html")}">{t("contactUs")}{ic("arrow-right")}</a></div></section>'
def steps(l):
    return f'<section class="wrap how"><h2 data-r>{e(T["howT"][l])}</h2><ol class="steps">'+"".join(f'<li data-r><h3>{e(a[l])}</h3><p>{e(b[l])}</p></li>' for a,b in STEPS)+'</ol></section>'
def share(l):
    t=lambda k:e(T[k][l])
    return f'<div class="share"><span>{t("share")}</span><button type="button" data-share="tg" aria-label="Telegram">{ic("b-telegram")}</button><button type="button" data-share="x" aria-label="X">{ic("b-x")}</button><button type="button" data-share="fb" aria-label="Facebook">{ic("b-facebook")}</button><button type="button" class="cp" data-share="copy" data-done="{t("copied")}">{ic("link")}<b>{t("copy")}</b></button></div>'
def newslist(l,items):
    return '<div class="nlist">'+"".join(f'<a class="nrow" data-r href="{url(l,"news/"+n["slug"]+".html")}"><span class="nimg"><img src="{n["cover"].replace(".jpg","-640.jpg")}" alt="" loading="lazy" width="640" height="360"></span><span class="nt"><small>{e(n["category"][l])} · <time datetime="{n["date"]}">{date(l,n["date"])}</time></small><b>{e(n["title"][l])}</b><span>{e(n["summary"][l])}</span></span>{ic("arrow-up-right","ic go")}</a>' for n in items)+'</div>'
def order(l,name): return TG+"?text="+urllib.parse.quote(T["msg"][l].replace("{}",name))

def bento(l):
    t=lambda k:e(T[k][l]);d=lambda:f'<div class="demo" aria-hidden="true">'
    web=d()+'<div class="brw"><u><i></i><i></i><i></i></u><div><s class="s1"></s><s class="s2"></s><s class="s3"></s><em></em></div><div class="g"><s></s><s></s><s></s></div></div></div>'
    bot=d()+f'<div class="chat"><p class="me">{t("d_msg1")}</p><p class="ty"><i></i><i></i><i></i></p><p class="bo">{t("d_msg2")}</p></div></div>'
    app=d()+'<div class="ph"><div class="scr"><s class="a"></s><div><s></s><s></s></div><div><s></s><s></s></div></div><b></b></div></div>'
    pay=d()+f'<div class="pay"><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="34"/><path d="M25 41l11 11 20-23"/></svg><span>{t("d_pay")}</span></div></div>'
    adm=d()+'<div class="adm"><div class="bars">'+"".join(f'<i style="--h:{h}%;--n:{n}"></i>' for n,h in enumerate([38,54,46,70,62,88,76]))+'</div><svg viewBox="0 0 200 60" preserveAspectRatio="none"><path pathLength="1" d="M0 48C28 44 36 28 62 32S104 44 126 24s44-6 74-18"/></svg></div></div>'
    uni=d()+'<div class="uni"><i class="m1"></i><i class="m2"></i><i class="m3"></i><svg class="shp" viewBox="0 0 40 48"><path d="M20 1l6 20 12 15v5l-12-4H14L2 41v-5l12-15z" fill="#EAF6FF"/><path d="M20 1l3.200 11h-6.400z M2 36v5l5-1.700z M38 36v5l-5-1.700z" fill="#FF9A3D"/><ellipse cx="20" cy="21" rx="3.200" ry="6" fill="#3AA0FF"/><path class="fl" d="M15 38l2.500 9 2.500-9zM20 38l2.500 9 2.500-9z" fill="#42E8D5"/></svg></div></div>'
    c=[("b1",web,"w2"),("b2",bot,""),("b6",uni,""),("b5",adm,"w2"),("b3",app,""),("b4",pay,"")]
    c=[("b1",web,"w2"),("b2",bot,"w2"),("b6",uni,"w2"),("b5",adm,"w3"),("b4",pay,"w15"),("b3",app,"w15")]
    return '<div class="bento">'+"".join(f'<a class="bx {w}" data-r href="{url(l,"services.html")}">{dm}<h3>{t(k+"t")}</h3><p>{t(k+"d")}</p></a>' for k,dm,w in c)+'</div>'

for l in LANGS:
    t=lambda k:e(T[k][l]);raw=lambda k:T[k][l]
    # ---------- home
    stack="".join(world(g,l,i) for i,g in enumerate(GAMES))+"".join(mystery(g,l,len(GAMES)) for g in TEASER)
    body=f'''<section class="hero" id="hero"><canvas id="planet" aria-hidden="true"></canvas><div class="wrap"><div class="ht">
<p class="place">{t("place")}</p><h1>{lines([raw("hero1"),raw("hero2")])}</h1><p class="lead">{t("heroP")}</p>
<div class="btns"><a class="btn p" href="#games">{t("explore")}</a><a class="btn o" href="{url(l,"contact.html")}">{t("contactUs")}</a></div></div></div></section>
<section class="wrap worlds" id="games"><div class="sh"><h2 data-r>{t("worldsT")}</h2><p class="lead" data-r>{t("worldsP")}</p></div><div class="stack">{stack}</div></section>
<section class="wrap phil"><div class="pl"><h2 data-r>{t("philT")}</h2><p class="lead" data-r>{t("philP")}</p></div><div class="pr">{"".join(f'<div data-r><h3>{t(a)}</h3><p>{t(b)}</p></div>' for a,b in [("ph1t","ph1d"),("ph2t","ph2d"),("ph3t","ph3d")])}</div></section>
<section class="studio"><div class="wrap"><div class="sh"><h2 data-r>{t("studioT")}</h2><p class="lead" data-r>{t("studioP")}</p></div>{bento(l)}<div class="btns c"><a class="btn o" href="{url(l,"services.html")}">{t("allServices")}{ic("arrow-right")}</a></div></div></section>
{steps(l)}
<section class="wrap"><div class="sh row"><h2 data-r>{t("newsT")}</h2><a class="more" href="{url(l,"news.html")}">{t("allNews")}{ic("arrow-right")}</a></div>{newslist(l,NEWS[:3])}</section>
{cta(l)}'''
    page(l,"index.html",f"Tapvora — {raw('hero1').rstrip('.')}. {raw('hero2').rstrip('.')}",raw("heroP"),body,cls="home",planet=True,
      ld={"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":BASE+"/#org","name":"Tapvora","url":BASE+"/","logo":BASE+"/assets/icon-512.png","email":MAIL,"address":{"@type":"PostalAddress","addressLocality":"Tashkent","addressCountry":"UZ"},"sameAs":[u for _,_,u in SOC]+["https://t.me/tapvorastudio"]},{"@type":"WebSite","url":BASE+url(l,"index.html"),"name":"Tapvora","inLanguage":l,"publisher":{"@id":BASE+"/#org"}}]})
    # ---------- games
    genres=[g["genre"] for g in GAMES];stat=[x for x in("released","soon") if any(g["status"]==x for g in ALL)]
    def card(g):
        if g.get("teaser"): return f'<div class="gcard" data-title="{e(g["title"][l].lower())}" data-genre="" data-status="soon">{mystery(g,l,0,"h2")}</div>'
        d=url(l,"game/"+g["slug"]+".html")
        return f'<article class="gcard" data-title="{e(g["title"].lower())}" data-genre="{g["genre"]}" data-status="{g["status"]}" style="--ac:{g["accent"]}"><a class="gimg" href="{d}" aria-label="{e(g["title"])}">{art(g,sizes="(min-width:900px) 620px, 100vw")}<span class="veil"></span>{logo(g)}</a><div class="gb"><h2 class="vh">{e(g["title"])}</h2><p>{e(g["short"][l])}</p>{chips(g,l)}{buttons(g,l)}</div></article>'
    seg=lambda n,k,xs:f'<div class="seg" role="group" aria-label="{t(k)}" data-f="{n}"><button type="button" data-v="" aria-pressed="true">{t("all")}</button>'+"".join(f'<button type="button" data-v="{x}" aria-pressed="false">{t(x)}</button>' for x in xs)+'</div>'
    body=phead(raw("games"),raw("gamesP"))+f'''<section class="wrap gl"><div class="filters"><label class="srch">{ic("search")}<span class="vh">{t("search")}</span><input type="search" id="q" placeholder="{t("search")}" autocomplete="off"></label>{seg("genre","genre",genres)}{seg("status","status",stat)}</div>
<div class="glist" id="list">{"".join(card(g) for g in ALL)}</div><p class="none" id="none" role="status" hidden>{t("nothing")}</p></section>'''
    page(l,"games.html",f"{raw('games')} — Tapvora Games",raw("gamesP"),body,nav="games")
    # ---------- game detail
    for i,g in enumerate(GAMES):
        nx=GAMES[(i+1)%len(GAMES)]
        body=f'''<article class="gd" style="--ac:{g["accent"]}"><section class="gh">{art(g,eager=True)}<div class="veil"></div><div class="wrap"><h1>{logo(g,False)}</h1><p class="lead">{e(g["short"][l])}</p>{chips(g,l)}{buttons(g,l,False)}</div></section>
<section class="wrap gi"><div><h2>{t("aboutGame")}</h2><p class="lead">{e(g["description"][l])}</p>{share(l)}</div>
<div><h2>{t("inside")}</h2><ul class="feat">{"".join(f"<li>{ic('check')}{e(x)}</li>" for x in g["features"][l])}</ul></div></section>
{f'<section class="wrap"><h2>{t("modes")}</h2><ol class="modes">'+"".join(f"<li data-r>{e(x)}</li>" for x in g["modes"][l])+'</ol></section>' if g.get("modes") else ''}
<section class="wrap"><h2>{t("controls")}</h2><dl class="ctl">{"".join(f"<div><dt>{e(a[l])}</dt><dd>{e(b[l])}</dd></div>" for a,b in g["controls"])}<div><dt>{t("languages")}</dt><dd>{", ".join(g["languages"])}</dd></div></dl></section>
<a class="next" href="{url(l,"game/"+nx["slug"]+".html")}" style="--ac:{nx["accent"]}">{art(nx)}<span class="veil"></span><span class="wrap"><small>{t("nextGame")}</small><b>{e(nx["title"])}{ic("arrow-right")}</b></span></a></article>'''
        page(l,f"game/{g['slug']}.html",f"{g['title']} — Tapvora Games",g["description"][l],body,nav="games",og=g["slug"],
          ld={"@context":"https://schema.org","@type":"VideoGame","name":g["title"],"url":BASE+url(l,f"game/{g['slug']}.html"),"description":g["description"][l],"gamePlatform":["Web browser"],"applicationCategory":"Game","inLanguage":[x.lower() for x in g["languages"]],"image":f"{BASE}/assets/games/{g['slug']}.jpg","author":{"@type":"Organization","name":"Tapvora","url":BASE+"/"}})
    # ---------- services
    body=phead(raw("svcT"),raw("svcP"))+'<div class="wrap svc">'+"".join(f'<section class="sg"><h2>{t(k)}</h2><div>'+"".join(f'<article class="sr" data-r><span class="si">{ic(i)}</span><div><h3>{e(n[l])}</h3><p>{e(d[l])}</p></div><p class="res"><small>{t("get")}</small>{e(r[l])}</p><a class="btn o s" {ext(order(l,n[l]))} aria-label="{t("orderBtn")}: {e(n[l])}">{t("orderBtn")}</a></article>' for i,n,d,r in xs)+'</div></section>' for k,xs in G)+'</div>'+steps(l)+f'<section class="wrap faq"><h2 data-r>{t("faqT")}</h2><div>{"".join(f"<details><summary>{e(q[l])}{ic("chevron-down")}</summary><p>{e(a[l])}</p></details>" for q,a in FAQ)}</div></section>'+cta(l)
    page(l,"services.html",f"{raw('services')} — Tapvora Studio",raw("studioP"),body,nav="services",og="services",
      ld={"@context":"https://schema.org","@type":"ProfessionalService","name":"Tapvora Studio","url":BASE+url(l,"services.html"),"image":f"{BASE}/assets/og/services-{l}.jpg","address":{"@type":"PostalAddress","addressLocality":"Tashkent","addressCountry":"UZ"},"email":MAIL,"sameAs":["https://t.me/tapvorastudio"],"makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n[l],"description":d[l]}} for _,xs in G for _,n,d,_ in xs]})
    # ---------- about
    body=phead(raw("aboutT"),raw("aboutP"))+f'''<section class="wrap duo"><article data-r><h2>Tapvora Games</h2><p>{t("ab1")}</p><a class="more" href="{url(l,"games.html")}">{t("allGames")}{ic("arrow-right")}</a><div class="fan">{"".join(f'<img src="/assets/games/{g["slug"]}-640.jpg" alt="{e(g["title"])}" width="640" height="360" loading="lazy">' for g in GAMES)}</div></article>
<article data-r><h2>Tapvora Studio</h2><p>{t("ab2")}</p><a class="more" href="{url(l,"services.html")}">{t("allServices")}{ic("arrow-right")}</a><ul class="tags">{"".join(f"<li>{e(x[1][l])}</li>" for _,xs in G for x in xs)}</ul></article></section>
<section class="wrap phil"><div class="pl"><h2 data-r>{t("prT")}</h2></div><div class="pr">{"".join(f'<div data-r><h3>{t(a)}</h3><p>{t(b)}</p></div>' for a,b in [("y1t","y1d"),("y2t","y2d"),("y3t","y3d")])}</div></section>
<section class="tools" aria-label="{t("toolsT")}"><h2 class="wrap" data-r>{t("toolsT")}</h2><div class="mq"><ul>{"".join(f"<li>{x}</li>" for x in TOOLS)}</ul><ul aria-hidden="true">{"".join(f"<li>{x}</li>" for x in TOOLS)}</ul></div></section>'''+cta(l)
    page(l,"about.html",f"{raw('about')} — Tapvora",raw("aboutP"),body,nav="about")
    # ---------- news
    body=phead(raw("news"),raw("newsP"),f'<div class="btns"><a class="btn o" {ext(SOC[0][2])}>{ic("b-telegram")}{t("tgChannel")}</a></div>')+f'<section class="wrap">{newslist(l,NEWS) if NEWS else f"""<div class="empty"><h2>{t("noNewsT")}</h2><p>{t("noNewsP")}</p></div>"""}</section>'
    page(l,"news.html",f"{raw('news')} — Tapvora",raw("newsP"),body,nav="news",noindex=not NEWS)
    for n in NEWS:
        body=f'''<article class="post"><header class="wrap"><small>{e(n["category"][l])} · <time datetime="{n["date"]}">{date(l,n["date"])}</time></small><h1>{e(n["title"][l])}</h1></header><div class="wrap pimg"><img src="{n["cover"]}" srcset="{n["cover"].replace(".jpg","-640.jpg")} 640w, {n["cover"].replace(".jpg","-1280.jpg")} 1280w, {n["cover"]} 1920w" sizes="(min-width:1280px) 1240px, 100vw" alt="" width="1920" height="1080" fetchpriority="high"></div><div class="wrap ptxt">{"".join(f"<p>{e(p)}</p>" for p in n["body"][l])}{share(l)}<a class="more" href="{url(l,"news.html")}">{t("allNews")}{ic("arrow-right")}</a></div></article>'''
        page(l,f"news/{n['slug']}.html",n["title"][l]+" — Tapvora",n["summary"][l],body,nav="news",og="astro-dodge" if "astro" in n["slug"] else "home",otype="article",
          ld={"@context":"https://schema.org","@type":"NewsArticle","headline":n["title"][l],"datePublished":n["date"],"image":BASE+n["cover"],"inLanguage":l,"author":{"@type":"Organization","name":"Tapvora"},"publisher":{"@type":"Organization","name":"Tapvora"}})
    # ---------- contact
    opts="".join(f'<button type="button" class="opt" aria-pressed="false">{e(x[1][l])}</button>' for _,xs in G for x in xs)
    body=phead(raw("contactT"),raw("contactP"))+f'''<section class="wrap ct"><form id="brief" data-hi="{t("m_hi")}" data-need="{t("m_need")}" data-task="{t("m_task")}" data-time="{t("m_time")}" data-to="{TG}" action="{TG}">
<fieldset><legend>{t("f1")}</legend><div class="opts">{opts}</div></fieldset>
<label>{t("f2")}<textarea id="ft" rows="4" maxlength="900" placeholder="{t("f2h")}"></textarea></label><label>{t("f3")}<input id="fd" maxlength="80" placeholder="{t("f3h")}"></label>
<div class="btns"><button class="btn p big" type="submit">{ic("send")}{t("send")}</button><button class="btn o" type="button" id="cpm" data-done="{t("copied")}">{ic("copy")}<b>{t("copyMsg")}</b></button></div><p class="fine">{t("sendNote")}</p></form>
<aside><h2>{t("other")}</h2>{"".join(f'<a class="cl" {a}>{ic(i)}<span><small>{t(k)}</small>{v}</span></a>' for i,k,v,a in [("send","cOrder","@tapvora_admin",ext(TG)),("b-telegram","cStudio","@tapvorastudio",ext("https://t.me/tapvorastudio")),("b-telegram","cGames","@tapvoragames",ext(SOC[0][2])),("mail","cMail",MAIL,f'href="mailto:{MAIL}"')])}
<div class="socs">{"".join(f'<a {ext(u)} aria-label="{n}">{ic("b-"+k)}</a>' for k,n,u in SOC[1:])}</div></aside></section>'''
    page(l,"contact.html",f"{raw('contact')} — Tapvora",raw("contactP"),body,nav="contact")

t=lambda k:e(T[k]["uz"])
page("uz","404.html",f"404 — Tapvora",T["nfP"]["uz"],f'<section class="nf"><canvas id="planet" aria-hidden="true"></canvas><div class="wrap"><p class="n404" aria-hidden="true">404</p><h1>{t("notFound")}</h1><p class="lead">{t("nfP")}<br>{e(T["nfP"]["ru"])}<br>{e(T["nfP"]["en"])}</p><div class="btns"><a class="btn p" href="/">{t("goHome")}</a></div></div></section>',noindex=True,cls="home",planet=True)
slugs=json.dumps([g["slug"] for g in GAMES])
(OUT/"game.html").write_text(f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Tapvora Games</title><script>var i=new URLSearchParams(location.search).get("id");location.replace({slugs}.indexOf(i)>-1?"/game/"+i+".html":"/games.html")</script></head><body><a href="/games.html">Tapvora Games</a></body></html>\n')
alt=lambda p:"".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{BASE}{url(x,p)}"/>' for x in LANGS)
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+"".join(f"<url><loc>{BASE}{url(x,p)}</loc>{alt(p)}</url>\n" for p in PAGES for x in LANGS)+f"<url><loc>{BASE}/studio/</loc></url>\n<url><loc>{BASE}/privacy.html</loc></url>\n</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {BASE}/sitemap.xml\n")
(OUT/"site.webmanifest").write_text(json.dumps({"name":"Tapvora","short_name":"Tapvora","start_url":"/","display":"browser","background_color":"#080B14","theme_color":"#080B14","icons":[{"src":f"/assets/icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in(192,512)]}))
print("pages",len(PAGES)*3)
