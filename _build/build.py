#!/usr/bin/env python3
"""Gera o site da DASON em PT (raiz), EN (/en/) e ES (/es/).
   python3 _build/build.py             site final, na raiz do repositório
   python3 _build/build.py --preview D  prévia com caminhos relativos e envio simulado, na pasta D
   Nunca edite o HTML gerado. Textos: content.py e legal.py. Visual: site.css. Comportamento: site.js."""
import os, re, sys, json, html, shutil, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
from content import *; import content as X, legal, demos, cases as CS
PREVIEW = "--preview" in sys.argv
CLEAN = "--cloudflare" in sys.argv  # Cloudflare: endereços sem .html, 301 e cabeçalhos de segurança
OUT = os.path.abspath(sys.argv[sys.argv.index("--preview" if PREVIEW else "--cloudflare")+1]) if PREVIEW or CLEAN else REPO
LIVE = True       # felicitapilates.com.br no ar, conferido em 24/12/2026. False volta a ocultar os links para o site do cliente.
GA4 = "G-KV01H1KR00"          # ID de medição (G-XXXXXXX). Vazio = sem medição e sem aviso de cookies.
TIKTOK = "https://www.tiktok.com/@dasontech"
SITE = "https://dasontech.dev"; VER = __import__("hashlib").md5(b"".join(open(os.path.join(HERE,x),"rb").read() for x in ("site.css","site.js","3d.js","assistant.css","assistant.js"))+b"G").hexdigest()[:10]  # muda sempre que o código muda: o navegador nunca mistura versões
LP = ["", "en/", "es/"]; HL = ["pt-BR","en","es"]; e = html.escape
def strip(s): return html.unescape(re.sub(r"<[^>]+>","",s))
def u(i, p=""): return "/"+LP[i]+("" if p in ("","index") else p+("" if CLEAN else ".html"))
ARR = '<i aria-hidden="true">→</i>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.1" cy="6.9" r=".9" fill="currentColor" stroke="none"/></svg>'
TK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M14 3h2.9c.3 2.3 1.7 3.8 4.1 4v3c-1.600 0-2.900-.5-4-1.300v6.500a5.900 5.900 0 1 1-5.900-5.900c.4 0 .7 0 1 .1v3.100a2.800 2.800 0 1 0 1.900 2.700z"/></svg>'
ML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="2.8" y="5" width="18.4" height="14" rx="3"/><path d="M3.500 7l8.500 6.200L20.500 7"/></svg>'
CSP = "default-src 'self'; script-src 'self' 'unsafe-inline' https://challenges.cloudflare.com https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: https://*.google-analytics.com https://www.googletagmanager.com; connect-src 'self' https://dason-api.dandaraluciol.workers.dev https://formspree.io https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; frame-src https://challenges.cloudflare.com; form-action 'self' https://formspree.io; base-uri 'none'; object-src 'none'"
def cta(i, where, cls="", need="", s="", seg=""):
    q = f"?need={need}" if need else f"?s={s}" if s else ""
    if seg: q += ("&amp;" if q else "?")+"seg="+seg
    return f'<a class="btn mag {cls}" data-cta="{where}" href="{u(i,"contact")}{q}">{U["cta"][i]}</a>'
def logo(i): return f'<a class="logo" href="{u(i)}" aria-label="DASON, {U["home"][i]}"><i>D</i>ason<b>.</b></a>'
def langs(i, slug):
    N = ["PT","EN","ES"]; full = ["Português","English","Español"]
    return f'<div class="langs" role="group" aria-label="{U["lang"][i]}">' + "".join(f'<span aria-current="true"><span class="vh">{full[k]} </span>{N[k]}</span>'.replace("<span class=\"vh\">"+full[k]+" </span>","") if k==i else f'<a href="{u(k,slug)}" hreflang="{HL[k]}" lang="{HL[k]}" aria-label="{N[k]}, {full[k]}">{N[k]}</a>' for k in range(3)) + "</div>"
def crumbs(i, tr):
    li = "".join(f'<li><a href="{u(i,s)}">{n}</a></li>' if s is not None else f'<li><span aria-current="page">{n}</span></li>' for n,s in tr)
    return f'<nav class="bc" aria-label="{U["bc"][i]}"><ol>{li}</ol></nav>'
def bcld(i, tr, slug): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":SITE+u(i,slug if s is None else s)} for k,(n,s) in enumerate(tr)]}
def faqld(q, i): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a[i],"acceptedAnswer":{"@type":"Answer","text":b[i]}} for a,b in q]}
ORG = {"@type":"Organization","@id":SITE+"/#org","name":"DASON","alternateName":["DASON Tech","DASON Soluções Digitais"],"legalName":"DASON LTDA","url":SITE+"/","email":"contato@dasontech.dev","taxID":"61.076.954/0001-72","logo":{"@type":"ImageObject","url":SITE+"/icon-512.png","width":512,"height":512},"image":SITE+"/og-image.png","sameAs":["https://www.instagram.com/dasontech/",TIKTOK],"address":{"@type":"PostalAddress","addressCountry":"BR"},"areaServed":[{"@type":"Country","name":"Brazil"},{"@type":"Country","name":"Portugal"}],"knowsLanguage":["pt","en","es"]}
def org(i): return dict(ORG, description=X.A["d"][i], disambiguatingDescription=X.A["dis"][i], slogan=U["pos"][i], knowsAbout=[v["n"][i] for v in SVC.values()], hasOfferCatalog={"@type":"OfferCatalog","name":U["sol"][i],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":v["n"][i],"url":SITE+u(i,s)}} for s,v in SVC.items()]}, contactPoint={"@type":"ContactPoint","contactType":"sales","email":"contato@dasontech.dev","availableLanguage":["Portuguese","English","Spanish"]})
def offers(keys):
    num = lambda s: int(re.sub(r"[^0-9]","",s)); o = []
    for k in keys:
        n,a,z,c,d = PRICE[k]
        for v,cur,mon in ((a,"BRL",0),(z,"EUR",0)) if a else ((c,"BRL",1),(d,"EUR",1)):
            o.append({"@type":"Offer","name":n[0],"priceCurrency":cur,"eligibleRegion":{"@type":"Country","name":"BR" if cur=="BRL" else "PT"},"priceSpecification":dict({"@type":"UnitPriceSpecification" if mon else "PriceSpecification","minPrice":num(v),"priceCurrency":cur}, **({"unitCode":"MON"} if mon else {}))})
    return o
def page(i, slug, title, desc, body, ld=None, dark=False, index=True, final=True, bar=True, cur=None, txt=None, home=False, ig=True):
    url = SITE+u(i,slug); g = [org(i), {"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"DASON","alternateName":["DASON Tech","dasontech.dev"],"inLanguage":["pt-BR","en","es"],"publisher":{"@id":SITE+"/#org"}}] + (ld or [])
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE+u(k,slug)}">' for h,k in [("pt",0),("en",1),("es",2),("x-default",0)]) if index else ""
    og = f'{SITE}/og-image{["","-en","-es"][i]}.png'
    head = f'''<!doctype html>
<html lang="{HL[i]}"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{'' if index else '<meta name="robots" content="noindex,follow">'}<link rel="canonical" href="{url}">{alt}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/icon-192.png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="{'#0A0A0B' if dark else '#FFFFFF'}">
<meta property="og:type" content="website"><meta property="og:site_name" content="DASON"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{['pt_BR','en_US','es_ES'][i]}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(U['pos'][i])}"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/instrument-serif-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/instrument-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={VER}"><link rel="stylesheet" href="/assets/assistant.css?v={VER}">
<script>(function(){{var h=document.documentElement;h.classList.add("js");setTimeout(function(){{if(!window.__dason)h.classList.remove("js")}},3500);{INTRO if home else ''}}})()</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script></head>
<body data-page="{slug}"><a class="skip" href="#main">{U["skip"][i]}</a>'''
    if home: head += f'<div class="intro" aria-hidden="true"><div class="in-w"><span class="script in-t">{U["welcome"][i]}</span><div class="in-l">' + "".join(f'<span style="--i:{k}"><i>{c}</i></span>' for k,c in enumerate("Dason")) + '<b class="in-d"></b></div></div></div>'
    svcs = "".join(f'<a href="{u(i,s)}"{" aria-current=page" if s==slug else ""}><b>{v["n"][i]}</b><span>{v["l"][i]}</span></a>' for s,v in SVC.items())
    cs = " here" if (slug in SVC or slug=="solutions") else ""
    ac = lambda s: ' aria-current="page"' if s==slug else ""
    head += f'''<header class="hd{' on-dark' if dark else ''}"><div class="wrap hd-in">{logo(i)}<nav class="nav" aria-label="{U["menu"][i]}"><ul><li class="dd"><button type="button" class="dd-b{cs}" aria-expanded="false" aria-controls="ddp">{U["sol"][i]}<svg viewBox="0 0 10 6" fill="none" stroke="currentColor" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><div class="dd-p" id="ddp">{svcs}<a class="all" href="{u(i,"solutions")}"><b>{U["allsol"][i]} →</b></a></div></li><li><a href="{u(i,"projects")}"{ac("projects")}>{U["proj"][i]}</a></li><li><a href="{u(i,"about")}"{ac("about")}>{U["about"][i]}</a></li></ul></nav>{langs(i,slug if slug!="404" else "")}<a class="btn sm" data-cta="header" href="{u(i,"contact")}">{U["ctas"][i]}</a><button type="button" class="mb" aria-expanded="false" aria-controls="mnav" aria-label="{U["openm"][i]}" data-o="{U["openm"][i]}" data-c="{U["closem"][i]}"><i></i><i></i></button></div></header>
<div class="mnav" id="mnav"><nav aria-label="{U["menu"][i]}"><ul class="m1"><li><a href="{u(i,"solutions")}">{U["sol"][i]}</a><div class="m2">{"".join(f'<a href="{u(i,s)}">{v["n"][i]}</a>' for s,v in SVC.items())}</div></li><li><a href="{u(i,"projects")}">{U["proj"][i]}</a></li><li><a href="{u(i,"about")}">{U["about"][i]}</a></li><li><a href="{u(i,"contact")}">{U["contact"][i]}</a></li></ul></nav><div class="bot">{langs(i,slug if slug!="404" else "")}<a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></div></div>
<main id="main">'''
    fin = f'''<section class="sec gk fin{"" if home else " sm"}" data-th="d" aria-labelledby="fin-h"><div class="wrap"><h2 id="fin-h" class="ln">{f"""<span class="script">{FIN["s"][i]}</span>{FIN["h"][i]}""" if home else FIN["p"][i]}</h2><div class="acts rv" style="margin-top:0">{cta(i,"final",s=slug if slug in SVC else "")}</div></div></section>''' if final else ""
    ft = f'''</main><footer class="ft" data-th="d"><div class="wrap"><div class="ft-g"><div>{logo(i)}<p>{U["pos"][i]}</p></div>
<nav aria-label="{U["company"][i]}"><h2>{U["company"][i]}</h2><ul><li><a href="{u(i,"solutions")}">{U["sol"][i]}</a></li><li><a href="{u(i,"projects")}">{U["proj"][i]}</a></li><li><a href="{u(i,"about")}">{U["about"][i]}</a></li><li><a href="{u(i,"contact")}">{U["contact"][i]}</a></li></ul></nav>
<nav aria-label="{U["legal"][i]}"><h2>{U["legal"][i]}</h2><ul><li><a href="{u(i,"legal-notice")}">{U["notice"][i]}</a></li><li><a href="{u(i,"privacy")}">{U["priv"][i]}</a></li><li><a href="{u(i,"cookies")}">{U["cook"][i]}</a></li><li><a href="{u(i,"terms")}">{U["terms"][i]}</a></li><li><a href="{u(i,"legal")}">{U["docs"][i]}</a></li><li><button type="button" data-ck-open>{U["ckp"][i]}</button></li></ul></nav>
<div class="soc"><h2>{U["follow"][i]}</h2><ul><li><a href="mailto:contato@dasontech.dev">{ML}contato@dasontech.dev</a></li><li><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener" aria-label="Instagram: @dasontech">{IG}@dasontech</a></li><li><a href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok: @dasontech">{TK}@dasontech</a></li></ul></div></div>
<div class="ft-b"><span>DASON LTDA</span><span>CNPJ 61.076.954/0001-72</span>{langs(i,slug if slug!="404" else "")}</div></div></footer>
<button type="button" class="top" aria-label="{U["top"][i]}"><span aria-hidden="true">↑</span></button>'''
    if bar: ft += f'<aside class="bar" aria-label="{U["contact"][i]}"><a class="btn inv" data-cta="mobile-bar" href="{u(i,"contact")}">{U["ctas"][i]}</a></aside>'
    if ig: ft += f'<aside class="ig" hidden aria-label="{U["ph"][i]}"><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener">{IG}<div><b>{U["igt"][i]}</b><span>{U["igs"][i]}</span></div></a><button type="button" aria-label="{U["close"][i]}">×</button></aside>'
    ft += f'''<div class="ckb" id="ck" role="dialog" aria-label="{U["ckp"][i]}" hidden><div class="l1"><div class="ctx"><h2>{X.CK["h"][i]}</h2><p>{X.CK["p"][i]} <a href="{u(i,"cookies")}">{X.CK["pol"][i]}</a></p></div><div class="bts"><button type="button" data-ck="none">{X.CK["none"][i]}</button><button type="button" data-ck="all">{X.CK["all"][i]}</button><button type="button" class="w2" data-ck="more">{X.CK["more"][i]}</button></div></div>
<div class="l2" hidden><h2 tabindex="-1">{U["ckp"][i]}</h2><p style="margin-bottom:16px"><a href="{u(i,"cookies")}">{X.CK["pol"][i]}</a></p><label><input type="checkbox" checked disabled><span><b>{X.CK["n"][i]}</b>{X.CK["nt"][i]}</span></label><label><input type="checkbox" id="ck-a"><span><b>{X.CK["a"][i]}</b>{X.CK["at"][i]}</span></label><div class="bts"><button type="button" data-ck="none">{X.CK["none"][i]}</button><button type="button" data-ck="save">{X.CK["save"][i]}</button></div></div></div>'''
    if txt: ft += f'<script type="application/json" id="txt">{json.dumps(txt,ensure_ascii=False)}</script>'
    ft += f'<script src="/assets/config.js?v={VER}" defer></script><script src="/assets/assistant.js?v={VER}" defer></script><script src="/assets/site.js?v={VER}" defer></script></body></html>'
    write(LP[i]+(slug if slug else "index")+".html" if slug!="index" else LP[i]+"index.html", head+body+fin+ft)
INTRO = 'try{var s=sessionStorage,l=localStorage;if(!s.getItem("dason-in")&&!location.hash&&!matchMedia("(prefers-reduced-motion: reduce)").matches){s.setItem("dason-in","1");h.classList.add("intro-on");if(l.getItem("dason-seen"))h.classList.add("intro-short");else l.setItem("dason-seen","1")}}catch(x){}'
PAGES = []
def write(path, t):
    if PREVIEW:
        up = "../"*path.count("/")
        t = re.sub(r'(href|src|poster|data-src|data-js|data-bin|data-ok|data-d|data-t|data-m)="/([^"/][^"]*)?"', lambda m: f'{m[1]}="{up}{m[2] or "index.html"}"', t)
        t = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="'+m[1].replace('/assets/',up+'assets/')+'"', t)
        t = re.sub(r'(href="(?:\.\./)*)(\?|#)', r'\1index.html\2', t) if up else t
        t = re.sub(r'="((?:\.\./)*)(en|es)/"', r'="\1\2/index.html"', t)
        t = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t); t = t.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"',1)
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p,"w",encoding="utf-8").write(t); PAGES.append(path)

# ------------------------------------------------------------------ demonstrações
def demo(k, i, link=True): return demos.demo(k,i,u,U["know"][i],CONC[i],ARR,link)
CONC = T("Demonstração, dados fictícios","Demo, fictional data","Demostración, datos ficticios")
def dtxt(i): return {"demo":demos.data(i)}
def seq(n, alt, eager=False, w=960, h=960):
    ss = lambda k,l: ", ".join(f"/assets/r/{k}-{x}.webp {x}w" for x in l)
    return f'<div class="seq"><picture>' + (f'<source media="(max-width:820px)" srcset="{ss("hm",(640,1280))}" sizes="108vw">' if n=="h" else "") + f'<img src="/assets/r/{n}-1280.webp" srcset="{ss(n,(640,1280,1920,2560))}" sizes="(max-width:820px) 100vw, {"62vw" if n=="h" else "55vw"}" width="{w}" height="{h}" alt="{e(alt)}"{" fetchpriority=high" if eager else " loading=lazy"} decoding="async"></picture></div>'
def cost(i): return '<ul class="inv cost">' + "".join(f"<li><b>{a[i]}</b><span>{b[i]}</span><span class=wh>{c[i]}</span></li>" for a,b,c in X.SOL["cost"]) + "</ul>"
def nxt(i, w="when"): return re.sub(r"\b(e-mail)\b", r"<span class=nwr>\1</span>", _nxt(i, w))
def _nxt(i, w): return '<ol class="nx">' + "".join(f"<li><b>{a[i]}</b><span>{b[i]}</span></li>" for a,b in C["st"]) + f'</ol><p class="small wn">{C[w][i]}</p>'
def sectors(i):
    Q = X.SECT; I = Q["i"]
    tb = "".join(f'<button type="button" role="tab" id="st-{k}" data-sect="{k}" aria-controls="sp-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t,*_) in enumerate(I))
    pn = "".join(f'<div class="sp" role="tabpanel" id="sp-{k}" aria-labelledby="st-{k}"{"" if n==0 else " hidden"}><dl>' + "".join(f"<div><dt>{Q['k'][m][i]}</dt><dd>{x[i]}</dd></div>" for m,x in enumerate((a,b,c))) + f'</dl><div class="acts">{cta(i,"sector-"+k,s=l[0],seg=k)}' + "".join(f'<a class="lnk" data-svc="{z}" href="{u(i,z)}">{SVC[z]["n"][i]} {ARR}</a>' for z in l[:1]) + "</div></div>" for n,(k,_,_,a,b,c,l) in enumerate(I))
    return f'''<section class="sec" id="setores" data-th="l" aria-labelledby="sect-h"><div class="wrap"><div class="head"><h2 id="sect-h" class="ln">{Q["h"][i]}</h2><p class="lead rv">{Q["l"][i]}</p></div><div class="sct"><div class="sct-t" role="tablist" aria-orientation="vertical" aria-labelledby="sect-h">{tb}</div><div>{pn}<p class="small so">{Q["o"][i]}</p></div></div></div></section>'''

# ------------------------------------------------------------------ blocos
def steps(i, h="h3"): return '<ol class="steps">' + "".join(f"<li><{h}>{a[i]}</{h}><p>{b[i]}</p></li>" for a,b in STEPS) + "</ol>"
def faq(q, i): return '<div class="faq">' + "".join(f"<details><summary>{a[i]}</summary><p>{b[i]}</p></details>" for a,b in q) + "</div>"
def tri(l, i): return '<ul class="tri">' + "".join(f'<li class="rv" style="--d:{n*.08:.2f}s"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for n,(a,b) in enumerate(l)) + "</ul>"
# ------------------------------------------------------------------ cases (portfólio)
CU = CS.UI
SHOT_V = "v3"  # igual a V em make_case_shots.py
def mock(i, d, m, alt, href=None, eager=False, sizes="48vw", cur=None, label=""):
    tg = "a" if href else "div"; at = f' href="{href}"' + (f' data-cur="{cur}"' if cur else "") + (f' aria-label="{e(label)}"' if label else "") if href else ""
    ex = ' target="_blank" rel="noopener"' if href and href.startswith("http") else ""
    S = lambda n,k,L: ", ".join(f"/assets/cases/{n}-{k}-{SHOT_V}-{w}.webp {w}w" for w in L)
    return f'''<{tg} class="shot"{at}{ex}><div class="dsk"><picture><source media="(max-width:820px)" srcset="{S(d,"t",(640,960,1280,1720))}" sizes="82vw"><img src="/assets/cases/{d}-d-{SHOT_V}-1280.webp" srcset="{S(d,"d",(640,800,960,1280,1600,2240))}" sizes="{sizes}" width="1280" height="800" alt="{e(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"></picture></div><div class="mob"><img src="/assets/cases/{m}-m-{SHOT_V}-320.webp" srcset="{S(m,"m",(180,240,320,480))}" sizes="(max-width:820px) 21vw, 10.7vw" width="320" height="692" alt="" loading="lazy" decoding="async"></div></{tg}>'''
def kinds(i, c, cls="lt"): return "".join(f'<span class="tag {cls}{" dm" if k!="real" else ""}">{CS.KIND[k][i]}</span>' for k in c["kinds"])
def ccard(i, c, n=0):
    href = u(i,"projects/"+c["slug"]); d,m = c["cover"]
    return f'''<article class="cc rv" style="--d:{n*.08:.2f}s">{mock(i,d,m,c["n"],href,False,"39.5vw",U["explore"][i],c["n"]+": "+CU["full"][i])}<div class="cc-b"><div class="cc-k">{kinds(i,c)}</div><h3><a href="{href}">{c["n"]}</a></h3><p class="small cc-s">{c["seg"][i]}</p><p class="cc-o">{c["one"][i]}</p><ul class="cc-t">{"".join(f"<li>{t[i]}</li>" for t in c["tags"])}</ul><a class="lnk" href="{href}">{CU["full"][i]} {ARR}</a></div></article>'''
def cgrid(i, lim=None):
    L = CS.CASES[:lim] if lim else CS.CASES
    nx = f'<article class="cc cc-n rv"><div class="cc-b"><span class="tag lt">DASON</span><h3>{CU["next_h"][i]}</h3><p class="cc-o">{CU["next_p"][i]}</p><a class="lnk" data-cta="cases-next" href="{u(i,"contact")}">{CU["next_a"][i]} {ARR}</a></div></article>' if len(L) < 3 else ""
    return f'<div class="ccg{" cc3" if len(L)>2 else ""}">' + "".join(ccard(i,c,n) for n,c in enumerate(L)) + nx + "</div>"
def igsec(i):
    Q = X.P
    return f'''<section class="sec g900" data-th="d" aria-labelledby="ig-h"><div class="wrap ba"><div><span class="tag">{CS.KIND["real"][i]}</span><h2 id="ig-h" class="ln">{Q["bh"][i]}</h2><p class="lead rv" style="margin-top:24px">{Q["bp"][i]}</p><div class="chips cmpb" role="group" aria-label="{Q["sl"][i]}"><button type="button" class="chip" data-x="100" aria-pressed="false">{Q["b1"][i]}</button><button type="button" class="chip" data-x="0" aria-pressed="true">{Q["b2"][i]}</button></div><p class="cap">{Q["bc"][i]}</p></div><div class="rv"><div class="cmp" style="--x:0%"><img src="/assets/cases/instagram-antes.webp" width="961" height="1622" alt="{Q["a1"][i]}" loading="lazy"><img class="af" src="/assets/cases/instagram-depois-961.webp" srcset="/assets/cases/instagram-depois-961.webp 961w, /assets/cases/instagram-depois-1442.webp 1442w" sizes="(max-width:820px) 86vw, 400px" width="961" height="1622" alt="{Q["a2"][i]}" loading="lazy"><input type="range" min="0" max="100" value="0" aria-label="{Q["sl"][i]}"><span class="hd2" aria-hidden="true">↔</span></div></div></div></section>'''
def ext(href): return ' target="_blank" rel="noopener"' if href.startswith("http") else ""
def case_page(i, c, hm):
    slug = "projects/"+c["slug"]; tr = [hm,(U["proj"][i],"projects"),(c["n"],None)]
    back = f'<a class="lnk bk" href="{u(i,"projects")}"><i aria-hidden="true">←</i> {CU["all"][i]}</a>'
    d0,m0,_,a0 = c["shots"][0]
    chips = '<div class="chips lt" role="group" aria-label="'+CU["sel"][i]+'">' + "".join(f'<button type="button" class="chip" aria-pressed="{str(n==0).lower()}" data-d="/assets/cases/{d}-d-{SHOT_V}" data-t="/assets/cases/{d}-t-{SHOT_V}" data-m="/assets/cases/{m}-m-{SHOT_V}" data-dalt="{e(alt[i])}" data-malt="">{lb[i]}</button>' for n,(d,m,lb,alt) in enumerate(c["shots"])) + "</div>"
    facts = '<dl class="facts">' + "".join(f"<div><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in c["facts"]) + "</dl>"
    top = f'''<section class="sec" data-th="l" style="padding-top:clamp(10px,2vw,30px)"><div class="wrap"><article class="proj" data-shots><div class="rv">{mock(i,d0,m0,a0[i],None,True)}{chips}</div><div class="rv" style="--d:.12s"><h2 class="vh">{CU["ctx"][i]}</h2>{facts}</div></article></div></section>'''
    real = "".join(f'''<li class="cb rv" style="--d:{n*.1:.2f}s">{mock(i,b["img"][0],b["img"][1],b["h"][i],b["url"],False,"39.5vw",U["explore"][i],b["h"][i])}<span class="tag lt">{CS.KIND["real"][i]}</span><h3>{b["h"][i]}</h3><p>{b["p"][i]}</p><a class="lnk" href="{b["url"]}"{ext(b["url"])}>{CU[b["a"]][i]} <i aria-hidden="true">↗</i>{f'<span class="vh"> {CU["nt"][i]}</span>' if ext(b["url"]) else ""}</a></li>''' for n,b in enumerate(c["real"]))
    imp = f'''<section class="sec" data-th="l" aria-labelledby="imp-h"><div class="wrap"><div class="head"><h2 id="imp-h" class="ln">{CU["imp_h"][i]}</h2><p class="lead rv">{CU["imp_l"][i]}</p></div><ul class="cbl">{real}</ul></div></section>'''
    tb = "".join(f'<button type="button" role="tab" id="dt-{x["k"]}" aria-controls="dp-{x["k"]}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{x["h"][i]}</button>' for n,x in enumerate(c["demos"]))
    pn = "".join(f'''<div class="dp" role="tabpanel" id="dp-{x["k"]}" aria-labelledby="dt-{x["k"]}"{"" if n==0 else " hidden"}>{mock(i,x["img"][0],x["img"][1],x["h"][i]+" · "+CS.KIND["demo"][i],x["url"],False,"44.5vw",U["explore"][i],CU["open"][i]+": "+x["h"][i])}<div class="dp-t"><span class="tag lt dm">{CS.KIND["demo"][i]}</span><h3>{x["h"][i]}</h3><dl><div><dt>{CU["prob"][i]}</dt><dd>{x["pr"][i]}</dd></div><div><dt>{CU["how"][i]}</dt><dd>{x["hw"][i]}</dd></div></dl><a class="lnk" href="{x["url"]}" target="_blank" rel="noopener">{CU["open"][i]} <i aria-hidden="true">↗</i><span class="vh"> {CU["nt"][i]}</span></a></div></div>''' for n,x in enumerate(c["demos"]))
    dem = f'''<section class="sec g100" id="demos" data-th="l" aria-labelledby="dem-h"><div class="wrap"><div class="head"><h2 id="dem-h" class="ln">{CU["dem_h"][i]}</h2><p class="lead rv">{CU["dem_l"][i]}</p></div><div class="tabs" role="tablist" aria-label="{CU["dem_tl"][i]}"><span class="ind" aria-hidden="true"></span>{tb}</div>{pn}</div></section>''' if c["demos"] else ""
    vid = f'''<section class="sec" data-th="l" aria-labelledby="vid-h"><div class="wrap"><h2 id="vid-h" class="ln">{CU["vid_h"][i]}</h2><div class="vids">{"".join(f'<figure class="vd rv"><video src="{v["src"]}" poster="{v["poster"]}" controls preload="none" playsinline></video><figcaption>{v["t"][i]}</figcaption></figure>' for v in c["videos"])}</div></div></section>''' if c["videos"] else ""
    end = cnext(i,c)
    body = ph(i,tr,c["n"],c["lead"][i],"g100",f'<div class="cc-k" style="margin-top:22px">{kinds(i,c)}</div>') + top + (moves(i,c) if c.get("moves") else "") + imp + (igsec(i) if c.get("ig") else "") + dem + vid + end
    ld = [bcld(i,tr,slug),{"@type":"CreativeWork","name":c["n"],"headline":strip(c["title"][i]),"description":c["desc"][i],"creator":{"@id":SITE+"/#org"},"image":SITE+f"/assets/cases/{c['cover'][0]}-d-{SHOT_V}-1280.webp","url":SITE+u(i,slug),"inLanguage":HL[i]}]
    page(i,slug,c["title"][i],c["desc"][i],body,ld)

VID_V = "v1"  # suba ao trocar um vídeo: o navegador guarda o arquivo por 30 dias
KTH = lambda c: f'--kb:{c["th"]["bg"]};--ki:{c["th"]["ink"]};--ka:{c["th"]["ac"]}'
def vids(i, v, alt, mob=True):
    f = lambda k,w,h,a: f'<div class="k{k}"><video muted loop playsinline preload="none" width="{w}" height="{h}" poster="/assets/cases/{v}-{k}-{VID_V}.webp" data-src="/assets/cases/{v}-{k}-{VID_V}.mp4"{a}></video></div>'
    return f'<div class="kv" data-vids>{f("d",1280,800,f' aria-label="{e(alt)}"')}{f("m",390,844,' aria-hidden="true"') if mob else ""}<button type="button" class="kb" data-a="{CU["pause"][i]}" data-b="{CU["play"][i]}" aria-label="{CU["play"][i]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M8 5.500v13l11-6.500z"/><path class="pa" d="M7.500 5.500h3v13h-3zM13.500 5.500h3v13h-3z"/></svg></button></div>'
def crow(i, c, n):
    """Linha grande da página de projetos, na cor de cada cliente."""
    href = u(i,"projects/"+c["slug"]); d,m = c["cover"]
    return f'''<article class="kr rv{" kdk" if c["th"]["dark"] else ""}{" kr2" if n%2 else ""}" style="{KTH(c)}"><div class="kr-m">{mock(i,d,m,c["n"],href,n==0,"48vw",U["explore"][i],c["n"]+": "+CU["full"][i])}</div><div class="kr-t"><div class="cc-k">{kinds(i,c)}</div><h2><a href="{href}">{c["n"]}</a></h2><p class="kr-s">{c["seg"][i]}</p><p class="kr-o">{c["one"][i]}</p><ul class="cc-t">{"".join(f"<li>{t[i]}</li>" for t in c["tags"][:5])}</ul><a class="lnk" href="{href}">{CU["full"][i]} {ARR}</a></div></article>'''
def moves(i, c):
    r = "".join(f'''<li class="mv rv"><div class="mv-m">{vids(i,m["v"],m["h"][i])}</div><div class="mv-t"><h3>{m["h"][i]}</h3><dl><div><dt>{CU["need"][i]}</dt><dd>{m["n"][i]}</dd></div><div><dt>{CU["sol"][i]}</dt><dd>{m["s"][i]}</dd></div></dl></div></li>''' for m in c["moves"])
    return f'''<section class="sec" data-th="l" aria-labelledby="mv-h" style="{KTH(c)}"><div class="wrap"><div class="head"><h2 id="mv-h" class="ln">{CU["mv_h"][i]}</h2><p class="lead rv">{CU["mv_l"][i]}</p></div><ul class="mvs">{r}</ul></div></section>'''
def live(i, c):
    L = CS.LIVE[c["live"]]
    if c["live"]=="prato":
        A = "/assets/cases/bia/"; im = lambda f,w,h,k: f'<img class="{k}" src="{A}{f}.webp" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
        box = f'<div class="pt" aria-hidden="true">{im("folha1",260,146,"f1")}{im("folha2",260,118,"f2")}{im("folha3",260,166,"f3")}{im("prato",900,900,"pr")}{im("abacate",480,480,"g0")}{im("laranjas",480,480,"g1")}{im("mirtilos",480,480,"g2")}</div>'
        tx = "".join(f'<li><button type="button" aria-pressed="{str(n==0).lower()}"><b>{a[i]}</b><span>{b[i]}</span></button></li>' for n,(a,b) in enumerate(L["k"]))
        inner = f'<div class="wrap lv lv-p" data-prato><div><h2 id="lv-h" class="ln">{L["h"][i]}</h2><p class="lead">{L["p"][i]}</p><ul class="lv-l">{tx}</ul></div>{box}</div>'
    else:
        tx = "".join(f'<button type="button" class="chip" data-k="{k}" data-tx="{e(b[i])}" aria-pressed="{str(n==0).lower()}">{a[i]}</button>' for n,(k,a,b) in enumerate(L["k"]))
        inner = f'''<div class="wrap lv lv-c"><div><h2 id="lv-h" class="ln">{L["h"][i]}</h2><p class="lead">{L["p"][i]}</p><div class="chips" role="group" aria-label="{L["g"][i]}" hidden>{tx}</div><p class="lv-x" aria-live="polite" hidden>{L["k"][0][2][i]}</p></div><div class="lv-s" data-live data-js="/assets/cases/alvaro/corpo3d.js" data-bin="/assets/cases/alvaro/corpo.json" data-err="{e(L["err"][i])}"><img src="/assets/cases/alvaro/corpo-poster.webp" width="1100" height="1100" alt="{e(L["a"][i])}" loading="lazy" decoding="async"><canvas aria-hidden="true"></canvas><button type="button" class="btn inv lv-b" data-w="{L["w"][i]}">{L["b"][i]}</button><p class="lv-d" hidden>{L["d"][i]}</p></div></div>'''
    return f'<section class="sec klv{" kdk" if c["th"]["dark"] else ""}" data-th="{"d" if c["th"]["dark"] else "l"}" aria-labelledby="lv-h" style="{KTH(c)}">{inner}</section>'
def cnext(i, c):
    L = CS.CASES; n = L[(L.index(c)+1)%len(L)]; href = u(i,"projects/"+n["slug"])
    return f'<section class="sec cnav" data-th="l" style="padding-block:clamp(40px,5vw,70px)"><div class="wrap knx"><a class="lnk bk" href="{u(i,"projects")}"><i aria-hidden="true">←</i> {CU["all"][i]}</a><a class="knx-n" href="{href}"><small>{CU["nextc"][i]}</small><b>{n["n"]} {ARR}</b></a></div></section>'
def case_page2(i, c, hm):
    slug = "projects/"+c["slug"]; tr = [hm,(U["proj"][i],"projects"),(c["n"],None)]; dk = c["th"]["dark"]; D = c["dna"]
    go = f'<a class="btn" href="{c["site"]}"{ext(c["site"])}>{CU["visit"][i]}<span class="vh"> {CU["nt"][i]}</span></a>' if c["site"] else f'<span class="ksoon">{CU["soon"][i]}</span>'
    film = f'''<section class="kf{" kdk" if dk else ""}" data-th="{"d" if dk else "l"}" style="{KTH(c)}"><div class="wrap">{vids(i,c["film"],c["film_a"][i])}<p class="cap">{CU["film_c"][i]}</p></div></section>'''
    ctx = f'''<section class="sec" data-th="l" style="padding-block:clamp(50px,6vw,96px) 0"><div class="wrap"><h2 class="vh">{CU["ctx"][i]}</h2><dl class="tri kfx">{"".join(f"<div class=rv><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in c["facts"])}</dl></div></section>'''
    sw = "".join(f'<li style="--s:{x}"><i aria-hidden="true"></i><b>{n[i]}</b><span>{x.upper()}</span></li>' for x,n in D["pal"])
    dna = f'''<section class="sec" data-th="l" aria-labelledby="dna-h"><div class="wrap kdna"><div><h2 id="dna-h" class="ln">{CU["dna_h"][i]}</h2>{"".join(f'<p class="lead rv">{p[i]}</p>' for p in D["p"])}</div><div class="rv">{mock(i,D["img"][0],D["img"][1],D["a"][i],None,False,"46vw")}</div><ul class="kpal" aria-label="{CU["pal"][i]}">{sw}</ul></div></section>'''
    mp = "".join(f'<li><b>{a[i]}</b><ul>{"".join(f"<li>{x[i]}</li>" for x in l)}</ul></li>' for a,l in c["map"])
    st = f'''<section class="sec g100" data-th="l" aria-labelledby="map-h"><div class="wrap"><div class="head"><h2 id="map-h" class="ln">{CU["map_h"][i]}</h2><p class="lead rv">{c["map_l"][i]}</p></div><ul class="kmap">{mp}</ul><h3 class="ktc">{CU["tech_h"][i]}</h3><ul class="ktec">{"".join(f'<li class="rv"><h4>{a[i]}</h4><p>{b[i]}</p></li>' for a,b in c["tech"])}</ul></div></section>'''
    pr = f'''<section class="sec" data-th="l" aria-labelledby="pr-h"><div class="wrap"><h2 id="pr-h" class="ln">{CU["proc_h"][i]}</h2>{tri(c["proc"],i)}</div></section>'''
    yo = f'''<section class="sec g900" data-th="d" aria-labelledby="yo-h"><div class="wrap kyo"><h2 id="yo-h" class="ln">{CU["you_h"][i]}</h2><ul>{"".join(f'<li><a data-svc="{s}" href="{u(i,s)}"><b>{t[i]}</b><span>{SVC[s]["n"][i]}</span>{ARR}</a></li>' for s,t in c["you"])}</ul></div></section>'''
    body = ph(i,tr,c["n"],c["lead"][i],"g100 kph",f'<div class="cc-k" style="margin-top:22px">{kinds(i,c)}</div><div class="acts">{go}</div>' if c["site"] else f'<div class="cc-k" style="margin-top:22px">{kinds(i,c)}</div>') + film + ctx + dna + moves(i,c) + live(i,c) + st + pr + yo + cnext(i,c)
    ld = [bcld(i,tr,slug),{"@type":"CreativeWork","name":c["n"],"headline":strip(c["title"][i]),"description":c["desc"][i],"creator":{"@id":SITE+"/#org"},"image":SITE+f"/assets/cases/{c['cover'][0]}-d-{SHOT_V}-1280.webp","url":SITE+u(i,slug),"inLanguage":HL[i]}]
    page(i,slug,c["title"][i],c["desc"][i],body,ld)

def inv(i, keys):
    li = ""
    for k in keys:
        n,a,b,c,d = PRICE[k]; f = X.SOL["frm"][i]; mo = X.SOL["mo"][i]
        x = f'<span><small>{X.SOL["imp"][i]}, {f}</small><br><span data-br="{a}" data-pt="{b}">{a}</span></span>' if a else f'<span><small>{X.SOL["imp"][i]}</small><br>{X.SOL["nomo"][i]}</span>'
        y = f'<span><small>{X.SOL["mon" if k=="seoc" else "monopt"][i]}, {f}</small><br><span data-br="{c+mo}" data-pt="{d+mo}">{c+mo}</span></span>' if c else f'<span><small>{X.SOL["mon"][i]}</small><br>{X.SOL["one"][i]}</span>'
        li += f"<li><b>{n[i]}</b>{x}{y}</li>"
    return f'<div class="mkt" role="group" aria-label="{X.SOL["mk"][i]}"><button type="button" data-m="br" aria-pressed="true">{X.SOL["br"][i]}</button><button type="button" data-m="pt" aria-pressed="false">{X.SOL["pt"][i]}</button></div><ul class="inv">{li}</ul>'.replace('data-m="br"','data-m="br"')
def ess(i):
    E = X.ESS; w = X.SOL; n,a,b,_,_ = PRICE["ess"]
    xs = "".join(f'<li><b>{t[i]}</b><span>{p[i]}</span><span data-br="{x+(w["mo"][i] if m else "")}" data-pt="{y+(w["mo"][i] if m else "")}">{x+(w["mo"][i] if m else "")}</span></li>' for t,p,x,y,m in E["x"])
    tk = lambda l: "".join(f"<li>{x}</li>" for x in l)
    return f'''<section class="sec" id="essencial" data-th="l" aria-labelledby="es-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><div class="head"><h2 id="es-h" class="ln">{E["h"][i]}</h2><p class="lead rv">{E["l"][i]}</p></div><p class="ppr esp"><small>{w["pki"][i]}</small><b data-br="{a}" data-pt="{b}">{a}</b></p><div class="two"><div class="rv"><h3 style="margin-bottom:16px">{w["incl"][i]}</h3><ul class="ticks">{tk(E["inc"][i])}</ul></div><div class="rv" style="--d:.1s"><h3 style="margin-bottom:16px">{E["outh"][i]}</h3><ul class="ticks no">{tk(E["out"][i])}</ul></div></div><h3 style="margin-top:clamp(40px,5vw,70px)">{E["xh"][i]}</h3><ul class="inv esx">{xs}</ul><p class="small" style="margin-top:20px;max-width:75ch">{E["g"][i]}</p><p class="small" style="margin-top:10px;max-width:75ch">{E["dif"][i]}</p><div class="acts" style="margin-top:28px">{cta(i,"essential",s="essential")}</div></div></section>'''
def moments(i):
    M = X.MOM; href = lambda h: u(i,h.split("#")[0])+"#"+h.split("#")[1]
    return f'''<section class="sec g100" id="comecar" data-th="l" aria-labelledby="mo-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><div class="head"><h2 id="mo-h" class="ln">{M["h"][i]}</h2><p class="lead rv">{M["l"][i]}</p></div><ol class="mom">''' + "".join(f'<li><h3>{a[i]}</h3><p>{b[i]}</p><p class="mw">{c[i]}</p><p class="ppr"><small>{M["frm"][i]}</small><b data-br="{x}" data-pt="{y}">{x}</b></p><a class="lnk" href="{href(h)}">{l[i]} {ARR}</a></li>' for a,b,c,x,y,l,h in M["m"]) + "</ol></div></section>"
def ph(i, tr, h1, lead="", cls="", after=""): return f'<section class="ph {cls}" data-th="{"d" if cls in ("gk","g900") else "l"}"><div class="pd" aria-hidden="true"></div><div class="wrap">{crumbs(i,tr)}<h1>{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{after}</div></section>'

for i in range(3):
    H = X.HOME; hm = (U["home"][i],"")
    # ---- início
    nb = "".join(f'<button type="button" role="tab" id="nt-{k}" data-need="{k}" aria-controls="np-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t,_,_) in enumerate(H["needs"]))
    np = "".join(f'<div class="np" role="tabpanel" id="np-{k}" aria-labelledby="nt-{k}"{"" if n==0 else " hidden"}><p>{p[i]}</p><ul>' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}">{SVC[s]["n"][i]}<span aria-hidden="true">→</span></a></li>' for s in l) + f'</ul><div class="acts">{cta(i,"need-"+k,"",k)}</div></div>' for n,(k,_,p,l) in enumerate(H["needs"]))
    dt = "".join(f'<button type="button" role="tab" id="dt-{k}" aria-controls="d-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t) in enumerate(demos.TABS))
    dp = "".join(f'<div role="tabpanel" id="d-{k}" aria-labelledby="dt-{k}"{"" if n==0 else " hidden"}>{demo(k,i)}</div>' for n,(k,_) in enumerate(demos.TABS))
    stg = '<div class="stage">'+"".join(seq("n"+str(n+1),H["nalt"][n][i],False,980,843).replace('class="seq"','class="seq cur-s"' if n==0 else 'class="seq"') for n in range(3))+f'<p class="cap">{H["fict"][i]}</p></div>'
    body = f'''<section class="hero" data-th="l"><div class="hero-s"><div class="hero-b"><div class="orb" aria-hidden="true"></div><div class="wrap hero-in"><h1>{H["h1"][i]}</h1><p class="lead">{H["lead"][i]}</p><div class="acts">{cta(i,"hero")}<a class="lnk" href="{u(i,"solutions")}">{U["allsol"][i]} {ARR}</a></div></div></div><div class="scene">{seq("h",H["halt"][i],True)}<span class="ring" aria-hidden="true"></span></div><div class="layers"><div role="group" aria-label="{H["layl"][i]}">{"".join(f'<button type="button" data-k="{n}" data-t="{e(t[i])}" aria-pressed="{str(n==0).lower()}">{a[i]}</button>' for n,(a,t) in enumerate(H["layers"]))}</div><p>{H["layers"][0][1][i]}</p></div></div></section>
<section class="sec gk need" data-th="d" aria-labelledby="need-h"><div class="spot" aria-hidden="true"></div><div class="wrap"><div class="head"><h2 id="need-h" class="ln">{H["nh"][i]}</h2><p class="lead rv">{H["nl"][i]}</p></div><div class="need-g"><div><div class="need-t" role="tablist" aria-orientation="vertical" aria-labelledby="need-h">{nb}</div>{np}</div>{stg}</div></div></section>
{sectors(i)}
<section class="sec g100" id="demo" data-th="l" aria-labelledby="demo-h"><div class="wrap"><div class="head"><h2 id="demo-h" class="ln">{H["dh"][i]}</h2><p class="lead rv">{H["dl"][i]}</p></div><div class="tabs" role="tablist" aria-label="{demos.TL[i]}"><span class="ind" aria-hidden="true"></span>{dt}</div>{dp}</div></section>
<section class="sec" data-th="l" aria-labelledby="proj-h"><div class="wrap"><div class="head"><h2 id="proj-h" class="ln">{H["ph"][i]}</h2><p class="lead rv">{H["pl"][i]}</p></div>{cgrid(i,3)}<div class="acts" style="margin-top:clamp(28px,3vw,44px)"><a class="lnk" href="{u(i,"projects")}">{CU["all"][i]} {ARR}</a></div></div></section>
<section class="sec g900" id="metodo" data-th="d" aria-labelledby="mtd-h"><div class="wrap mtd"><div class="mtd-l"><h2 id="mtd-h" class="ln">{H["mh"][i]}</h2><p class="lead rv" style="margin-top:24px">{H["ml"][i]}</p><a class="lnk" style="margin-top:22px" href="{u(i,"about")}#seguranca">{X.A["shl"][i]} {ARR}</a></div>{steps(i)}</div></section>
<section class="sec g100" data-th="l" aria-labelledby="faq-h"><div class="wrap faqg"><h2 id="faq-h" class="ln">{H["fh"][i]}</h2>{faq(H["faq"],i)}</div></section>'''
    page(i,"index",H["title"][i],H["desc"][i],body,[faqld(H["faq"],i)],home=True,txt=dtxt(i))
    # ---- soluções
    S = X.SOL; tr = [hm,(U["sol"][i],None)]; fr = ""
    for n,(k,(nm,q,_)) in enumerate(FRONT.items()):
        fr += f'<section class="sec {["","g100","gk"][n]}" id="{k}" data-th="{"d" if n==2 else "l"}" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap front"><div><h2 class="ln">{nm[i]}</h2><p class="q">{q[i]}</p></div><ul class="svc">' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}"><h3>{v["n"][i]}</h3><p>{v["l"][i]}</p>{ARR}</a></li>' for s,v in SVC.items() if v["f"]==k or (k=="sales" and s=="ai-agents-automation" and False)) + "</ul></div></section>"
    pp = lambda n: "" if not X.PACKP[n] else f'<p class="ppr"><small>{S["pki"][i]}</small><b data-br="{X.PACKP[n][0]}" data-pt="{X.PACKP[n][1]}">{X.PACKP[n][0]}</b></p>'
    pk = "".join(f'<li class="pack rv"><h3>{a[i]}</h3><p>{b[i]}</p>{pp(n)}<p class="bo">{c[i]}</p></li>' for n,(a,b,c) in enumerate(S["packs"]))
    body = ph(i,tr,S["h1"][i],S["lead"][i],"g900") + moments(i) + fr + f'''<section class="sec" id="investment" data-th="l" aria-labelledby="in-h"><div class="wrap"><div class="head" style="margin-bottom:44px"><h2 id="in-h" class="ln">{S["ih"][i]}</h2><p class="lead rv">{S["il"][i]}</p></div>{inv(i,["gbp","ess","lp","site","shop","seol","seoc","crm","auto","agent"])}<p class="small" style="margin-top:20px;max-width:70ch">{S["more"][i]}</p><h3 id="custos" class="coh">{S["ch"][i]}</h3>{cost(i)}</div></section>
<section class="sec g100" id="combinacoes" data-th="l" aria-labelledby="pk-h"><div class="wrap"><div class="head"><h2 id="pk-h" class="ln">{S["kh"][i]}</h2><p class="lead rv">{S["kl"][i]}</p></div><ul class="packs">{pk}</ul><p class="small" style="margin-top:22px;max-width:80ch">{S["kn"][i]}</p></div></section>'''
    page(i,"solutions",S["title"][i],S["desc"][i],body,[bcld(i,tr,"solutions"),{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"url":SITE+u(i,s),"name":v["n"][i]} for n,(s,v) in enumerate(SVC.items())]}],dark=True)
    # ---- páginas de solução
    for s,v in SVC.items():
        tr = [hm,(U["sol"][i],"solutions"),(v["n"][i],None)]
        val = inv(i,v["price"]) if v["price"] else ""
        pr = f'<section class="sec g50" data-th="l" aria-labelledby="iv-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><div class="head" style="margin-bottom:36px"><h2 id="iv-h" class="ln">{S["inv"][i]}</h2><p class="small">{S["il" if v["price"] else "prop"][i]}</p></div>{val}<p class="small ext"><b>{S["ext"][i]}:</b> {X.EXT[s][i]}. <a href="{u(i,"solutions")}#custos">{S["allc"][i]}</a></p></div></section>'
        body = ph(i,tr,v["h1"][i],"","gk",f'<div class="acts">{cta(i,"service-hero",s=s)}</div>') + f'''<section class="sec" data-th="l"><div class="wrap"><h2 class="vh">{S["what"][i]}</h2><p class="def rv">{v["d"][i]}</p><div class="two" style="margin-top:clamp(50px,7vw,110px)"><div class="rv"><h3 style="margin-bottom:16px">{S["when"][i]}</h3><ul class="ticks no">{"".join(f"<li>{x}</li>" for x in v["fit"][i])}</ul></div><div class="rv" style="--d:.1s"><h3 style="margin-bottom:16px">{S["incl"][i]}</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in v["inc"][i])}</ul></div></div></div></section>
<section class="sec g100 sdemo" data-th="l" aria-labelledby="sd-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><h2 id="sd-h" class="ln" style="margin-bottom:36px">{S["see"][i]}</h2>{demo(v["demo"],i,False)}</div></section>{ess(i) if s=="website-design" else ""}{pr}
<section class="sec" data-th="l"><div class="wrap faqg"><div><h2 class="ln">{H["fh"][i]}</h2><h3 style="margin:44px 0 6px;font-size:1.5rem">{S["rel"][i]}</h3>{"".join(f'<div><a class="lnk" data-svc="{r}" href="{u(i,r)}">{SVC[r]["n"][i]} {ARR}</a></div>' for r in v["rel"])}</div>{faq(v["faq"],i)}</div></section>'''
        page(i,s,v["title"][i],v["desc"][i],body,[bcld(i,tr,s),{"@type":"Service","name":v["n"][i],"description":v["d"][i],"serviceType":v["n"][i],"url":SITE+u(i,s),"provider":{"@id":SITE+"/#org"},"areaServed":ORG["areaServed"],**({"offers":offers(v["price"])} if v["price"] else {})},faqld(v["faq"],i)],dark=True,txt=dtxt(i))
    # ---- projetos (página principal de cases) e uma página por case
    Q = X.P; tr = [hm,(U["proj"][i],None)]
    body = ph(i,tr,CU["h1"][i],CU["lead"][i],"g100",f'<p class="small" style="margin-top:14px;max-width:62ch">{CU["note"][i]}</p>') + f'''<section class="sec" data-th="l" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap krs">{"".join(crow(i,c,n) for n,c in enumerate(CS.CASES))}</div></section>'''
    page(i,"projects",Q["title"][i],Q["desc"][i],body,[bcld(i,tr,"projects"),{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"url":SITE+u(i,"projects/"+c["slug"]),"name":c["n"]} for n,c in enumerate(CS.CASES)]}])
    for c in CS.CASES: (case_page2 if c.get("film") else case_page)(i,c,hm)
    # ---- sobre
    Z = X.A; tr = [hm,(U["about"][i],None)]
    body = ph(i,tr,Z["h1"][i],"","") + f'''<section class="sec" data-th="l" style="padding-top:0"><div class="wrap"><p class="def rv">{Z["d"][i]}</p><p class="lead rv" style="margin-top:28px">{Z["d2"][i]}</p></div></section>
<section class="sec gk" data-th="d" aria-labelledby="c-h"><div class="wrap"><h2 id="c-h" class="ln">{Z["ch"][i]}</h2>{tri(Z["c"],i)}</div></section>
<section class="sec g100" data-th="l" aria-labelledby="p-h"><div class="wrap"><h2 id="p-h" class="ln">{Z["ph"][i]}</h2>{tri(Z["p"],i)}</div></section>
<section class="sec g900" id="seguranca" data-th="d" aria-labelledby="s-h"><div class="wrap mtd"><div class="mtd-l"><h2 id="s-h" class="ln">{Z["sh"][i]}</h2><p class="lead rv" style="margin-top:24px">{Z["sl"][i]}</p><a class="lnk" style="margin-top:22px" href="{u(i,"legal")}">{Z["slk"][i]} {ARR}</a></div><ul class="grd">{"".join(f'<li class="rv"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for a,b in Z["s"])}</ul></div></section>
<section class="sec" data-th="l" aria-labelledby="e-h"><div class="wrap two"><h2 id="e-h" class="ln">{Z["eh"][i]}</h2><dl class="dl">{"".join(f"<div><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in Z["e"])}<div><dt>{C["email"][i]}</dt><dd><a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></dd></div></dl></div></section>
<section class="sec g100" data-th="l" aria-labelledby="q-h"><div class="wrap faqg"><h2 id="q-h" class="ln">{Z["qh"][i]}</h2>{faq(Z["q"],i)}</div></section>'''
    page(i,"about",Z["title"][i],Z["desc"][i],body,[bcld(i,tr,"about"),{"@type":"AboutPage","url":SITE+u(i,"about"),"mainEntity":{"@id":SITE+"/#org"},"about":{"@id":SITE+"/#org"}},faqld(Z["q"],i)])
    # ---- contato
    tr = [hm,(U["contact"][i],None)]; opt = f'<small>({C["opt"][i]})</small>'
    so = f'<option value="">{C["ch"][i]}</option><option value="unsure" data-front="Ainda não sei" data-pt="Ainda não sei">{C["un"][i]}</option>'
    for k,(nm,_,f) in FRONT.items(): so += f'<optgroup label="{nm[i]}"><option value="{k}" data-front="{f}" data-pt="{f}: quer ajuda para escolher">{nm[i]}: {C["gen"][i]}</option>' + (f'<option value="essential" data-front="{f}" data-pt="Site Essencial">{X.ESS["form"][i]}</option>' if k=="presence" else "") + "".join(f'<option value="{s}" data-front="{f}" data-pt="{e(v["n"][0])}">{v["n"][i]}</option>' for s,v in SVC.items() if v["f"]==k) + "</optgroup>"
    form = f'''<form id="lead" novalidate aria-label="{C["fh"][i]}" data-ok="{u(i,"thanks")}"><div class="fg"><div class="fd full"><label for="f-s">{C["so"][i]}</label><select id="f-s" name="solution" required>{so}</select></div>
<div class="fd full"><label for="f-m">{C["msg"][i]}<small class="hn">{C["hint"][i]}</small></label><textarea id="f-m" name="message" required maxlength="3000"></textarea></div>
<div class="fd"><label for="f-n">{C["name"][i]}</label><input id="f-n" name="name" autocomplete="name" required maxlength="120"></div><div class="fd"><label for="f-e">{C["email"][i]}</label><input id="f-e" name="email" type="email" inputmode="email" autocomplete="email" required maxlength="160"></div>
<div class="fd"><label for="f-c">{C["co"][i]} {opt}</label><input id="f-c" name="company" autocomplete="organization" maxlength="160"></div><div class="fd"><label for="f-p">{C["country"][i]}</label><select id="f-p" name="country" required><option value="">{C["ch"][i]}</option>{"".join(f'<option value="{a}">{b[i]}</option>' for a,b in C["cs"])}</select></div>
<div class="fd full"><label for="f-b">{C["bud"][i]} {opt}</label><select id="f-b" name="budget"><option value="">{C["nb"][i]}</option>{"".join(f'<option value="{b}" data-c="{a}">{t[i]}</option>' for a,b,t in C["b"])}</select></div>
<div class="fd full"><label class="ck"><input type="checkbox" name="consent" required><span>{C["ck"][i].replace("{privacy}",u(i,"privacy"))}</span></label></div></div>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><div class="fts"></div><p id="ferr" class="er" role="alert" tabindex="-1" hidden style="margin-top:20px"></p><p class="small" style="margin-top:22px">{C["free"][i]}</p><div class="acts" style="margin-top:18px"><button type="submit" class="btn">{C["send"][i]}</button></div></form>'''
    body = f'''<section class="ct"><div class="ct-l" data-th="d"><div>{crumbs(i,tr)}<h1>{C["h1"][i]}</h1><p class="lead">{C["lead"][i]}</p></div></div><div class="ct-n" data-th="d"><div><h2 class="nxh">{C["sth"][i]}</h2>{nxt(i)}<p class="small" style="margin-top:34px">{C["or_"][i]}<br><a style="color:#fff;font-size:1.1rem;display:inline-flex;min-height:44px;align-items:center" href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></p></div></div><div class="ct-r" data-th="l">{form}</div></section>'''
    page(i,"contact",C["title"][i],C["desc"][i],body,[bcld(i,tr,"contact"),{"@type":"ContactPage","url":SITE+u(i,"contact")}],final=False,bar=False,ig=False,txt={"form":C["er"][i],"seg":{x[0]:x[2][i] for x in X.SECT["i"]}})
    # ---- agradecimento e 404
    body = f'<section class="sec gk" data-th="d" style="min-height:100svh;display:grid;align-items:center"><div class="wrap"><p class="script" style="font-size:clamp(2rem,4vw,3.600rem);color:var(--n200)">{TH["s"][i]}</p><h1 style="margin-top:14px">{TH["h1"][i]}</h1><p class="lead" style="margin-top:26px">{TH["p"][i]}</p>{nxt(i,"when2")}<div class="acts"><a class="btn" href="{u(i)}">{TH["b"][i]}</a><a class="lnk" href="{u(i,"projects")}">{TH["v"][i]} {ARR}</a></div></div></section>'
    page(i,"thanks",TH["title"][i],TH["desc"][i],body,dark=True,index=False,final=False,bar=False,ig=False)
    if i==0:
        body = f'<section class="sec gk" data-th="d" style="min-height:100svh;display:grid;align-items:center"><div class="wrap"><h1>{NF["h1"][0]}</h1><p class="lead" style="margin-top:26px">{NF["p"][0]}</p><div class="acts"><a class="btn" href="/">{U["home"][0]}</a><a class="lnk" href="/solutions.html">{U["sol"][0]} {ARR}</a><a class="lnk" href="/projects.html">{U["proj"][0]} {ARR}</a><a class="lnk" href="/contact.html">{U["contact"][0]} {ARR}</a></div></div></section>'
        page(0,"404",NF["title"][0],strip(NF["p"][0]),body,dark=True,index=False,final=False,bar=False,ig=False)
    # ---- documentos legais
    docs = {s: legal.doc(i,s,REPO) for s in legal.SLUGS}
    for s in legal.SLUGS:
        h1,desc,a = docs[s]; tr = [hm,(docs["legal"][0],None if s=="legal" else "legal")] + ([] if s=="legal" else [(h1,None)])
        nav = "".join(f'<li><a href="{u(i,x)}"{" aria-current=page" if x==s else ""}>{docs[x][0]}</a></li>' for x in legal.SLUGS)
        body = ph(i,tr,h1,"","g100").replace("<h1>",'<h1 style="font-size:clamp(2.500rem,5vw,4.800rem)">') + f'<div class="wrap lg" data-th="l"><nav aria-label="{docs["legal"][0]}"><ul>{nav}</ul></nav><article class="doc">{a}</article></div>'
        page(i,s,f"{h1} | DASON",desc,body,[bcld(i,tr,s)],final=False,bar=False,ig=False)

# ------------------------------------------------------------------ redirecionamentos, sitemap, arquivos
INDEXED = ["index","solutions",*SVC,"projects",*["projects/"+c["slug"] for c in CS.CASES],"about","contact",*legal.SLUGS]
def redir(path, target):
    write(path, f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>DASON</title><link rel="canonical" href="{SITE}{target.split("#")[0]}"><meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}"+(location.search||""))</script></head><body><p><a href="{target}">DASON</a></p></body></html>')
OLD = {"diagnostic":"contact","how-we-work":"index","sales-copilot":"crm-sales-management","ai-customer-service":"ai-agents-automation","landing-pages-online-stores":"website-design","brand-content-design":"solutions","video-editing-production":"solutions",
 # endereços da primeira versão do site (o Google ainda os conhece)
 "ai-sales-copilot":"crm-sales-management","lead-follow-up-automation":"crm-sales-management","automatic-appointment-booking":"ai-agents-automation","automatic-customer-replies":"ai-agents-automation","automatic-payment-reminders":"ai-agents-automation","order-management-automation":"ai-agents-automation","save-time-on-admin-work":"ai-agents-automation","blog-content-strategy":"seo-geo-local-visibility","data-dashboards-reporting":"custom-software","brand-identity-design":"solutions","social-media-design":"solutions","services":"solutions","link-in-bio-pages":"website-design","website-care-plans":"website-design"}
if not PREVIEW:
    RD = {}
    for i in range(3):
        for a,z in OLD.items(): RD[LP[i]+a] = u(i,z)
    for s in INDEXED+["thanks"]+list(OLD): RD["pt/"+s] = u(0,OLD.get(s,s))
    if CLEAN:
        L = ["/pt / 301","/pt/ / 301"]
        for a,z in RD.items(): L += [f"/{a} {z} 301", f"/{a}.html {z} 301"]
        for s in INDEXED+["thanks"]:
            for i in range(3): L.append(f"/{LP[i]}{s}.html {u(i,s)} 301")
        open(OUT+"/_redirects","w").write("\n".join(dict.fromkeys(L))+"\n")
        open(OUT+"/_headers","w").write(f"""/*
  Content-Security-Policy: {CSP}; frame-ancestors 'none'; upgrade-insecure-requests
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
  Cross-Origin-Opener-Policy: same-origin

/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/r/*
  Cache-Control: public, max-age=2592000

/assets/cases/*
  Cache-Control: public, max-age=2592000

/thanks
  X-Robots-Tag: noindex

https://:projeto.:conta.workers.dev/*
  X-Robots-Tag: noindex
""")
    else:
        for a,z in RD.items(): redir(a+".html", z)
    day = datetime.date.today().isoformat(); sm = ""; LMF = os.path.join(HERE,"lastmod.json"); LM = json.load(open(LMF)) if os.path.exists(LMF) else {}
    def lm(i, s):
        t = open(os.path.join(OUT,LP[i]+s+".html"),encoding="utf-8").read(); m = re.sub(r"<[^>]+>"," ",t[t.index("<title>"):t.index("</title>")]+t[t.index('<main id="main">'):t.index("</main>")]); k = LP[i]+s; h = __import__("hashlib").md5(re.sub(r"\s+"," ",m).encode()).hexdigest()
        if LM.get(k,[0])[0] != h: LM[k] = [h,day]
        return LM[k][1]
    for s in INDEXED:
        for i in range(3): sm += f"<url><loc>{SITE+u(i,s)}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE+u(k,s)}"/>' for h,k in [("pt",0),("en",1),("es",2),("x-default",0)]) + f"<lastmod>{lm(i,s)}</lastmod></url>\n"
    open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+sm+"</urlset>\n")
    json.dump(LM,open(LMF,"w"),indent=0,sort_keys=True)
    open(OUT+"/llms.txt","w",encoding="utf-8").write(f"# DASON\n\n> {X.A['d'][0]}\n\n{X.A['dis'][0]}\n\n## Soluções\n\n" + "".join(f"- [{v['n'][0]}]({SITE+u(0,s)}): {strip(v['d'][0])}\n" for s,v in SVC.items()) + f"\n## Empresa\n\n- [Sobre a DASON]({SITE+u(0,'about')}): quem é, para quem trabalha e como decide\n- [Soluções e valores de partida]({SITE+u(0,'solutions')})\n- [Projetos realizados]({SITE+u(0,'projects')})\n" + "".join(f"- [Case {c['n']}]({SITE+u(0,'projects/'+c['slug'])}): {c['desc'][0]}\n" for c in CS.CASES) + f"- [Contato e diagnóstico gratuito]({SITE+u(0,'contact')})\n\n## Perguntas\n\n" + "".join(f"### {q[0]}\n\n{a[0]}\n\n" for q,a in X.A["q"]) + f"## Outros idiomas\n\n- [English]({SITE}/en/)\n- [Español]({SITE}/es/)\n")
    open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nSitemap: {SITE}/sitemap.xml\n")
    open(OUT+"/manifest.webmanifest","w").write(json.dumps({"name":"DASON","short_name":"DASON","lang":"pt-BR","start_url":"/","display":"browser","background_color":"#FFFFFF","theme_color":"#0A0A0B","icons":[{"src":f"/icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]},indent=1))
A = os.path.join(OUT,"assets"); os.makedirs(A,exist_ok=True)
esb = shutil.which("esbuild") or os.path.join(HERE,"..","..","esb","node_modules",".bin","esbuild")
for f in ("site.css","site.js","assistant.css","assistant.js"):
    t = open(os.path.join(HERE,f),encoding="utf-8").read()
    if os.path.exists(esb): t = subprocess.run([esb,"--minify","--loader="+f.split(".")[-1]],input=t,capture_output=True,text=True,check=True).stdout
    if PREVIEW: t = t.replace("url(/fonts/","url(../fonts/").replace('url("/fonts/','url("../fonts/')
    open(os.path.join(A,f),"w",encoding="utf-8").write(t)
if os.path.exists(esb): subprocess.run([esb,os.path.join(HERE,"3d.js"),"--bundle","--minify","--format=iife","--log-level=error","--alias:three="+os.path.join(HERE,"..","..","esb","node_modules","three"),"--outfile="+os.path.join(A,"3d.js")],check=True)
elif OUT != REPO: shutil.copy(os.path.join(REPO,"assets","3d.js"),A)
cfg = {"api":"https://dason-api.dandaraluciol.workers.dev","sitekey":"0x4AAAAAAGi_FwOevJTuWXDX","ga4":GA4}
if PREVIEW: cfg = {"api":"","sitekey":"","ga4":"G-PREVIA","preview":1}
open(os.path.join(A,"config.js"),"w").write("window.DASON_CFG="+json.dumps(cfg)+";")
if PREVIEW or CLEAN:
    for x in ("fonts","assets/cases","assets/r","demo"): shutil.copytree(os.path.join(REPO,x),os.path.join(OUT,x),dirs_exist_ok=True)
    for x in ("favicon.ico","favicon.png","favicon-48.png","icon-192.png","icon-512.png","apple-touch-icon.png","og-image.png","og-image-en.png","og-image-es.png")+(("manifest.webmanifest",) if PREVIEW else ()): shutil.copy(os.path.join(REPO,x),OUT)
print(len(PAGES),"páginas em",OUT)
