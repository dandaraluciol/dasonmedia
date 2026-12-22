#!/usr/bin/env python3
"""Gera o site da DASON em PT (raiz), EN (/en/) e ES (/es/).
   python3 _build/build.py             site final, na raiz do repositório
   python3 _build/build.py --preview D  prévia com caminhos relativos e envio simulado, na pasta D
   Nunca edite o HTML gerado. Textos: content.py e legal.py. Visual: site.css. Comportamento: site.js."""
import os, re, sys, json, html, shutil, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
from content import *; import content as X, legal
PREVIEW = "--preview" in sys.argv
OUT = os.path.abspath(sys.argv[sys.argv.index("--preview")+1]) if PREVIEW else REPO
GA4 = ""          # ID de medição (G-XXXXXXX). Vazio = sem medição e sem aviso de cookies.
TIKTOK = "https://www.tiktok.com/@dasontech"
SITE = "https://dasontech.dev"; VER = datetime.date.today().strftime("%Y%m%d")+"a"
LP = ["", "en/", "es/"]; HL = ["pt-BR","en","es"]; e = html.escape
def strip(s): return html.unescape(re.sub(r"<[^>]+>","",s))
def u(i, p=""): return "/"+LP[i]+("" if p in ("","index") else p+".html")
ARR = '<i aria-hidden="true">→</i>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.1" cy="6.9" r=".9" fill="currentColor" stroke="none"/></svg>'
TK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M14 3h2.9c.3 2.3 1.7 3.8 4.1 4v3c-1.600 0-2.900-.5-4-1.300v6.500a5.900 5.900 0 1 1-5.900-5.900c.4 0 .7 0 1 .1v3.100a2.800 2.800 0 1 0 1.900 2.700z"/></svg>'
ML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="2.8" y="5" width="18.4" height="14" rx="3"/><path d="M3.500 7l8.500 6.200L20.500 7"/></svg>'
CSP = "default-src 'self'; script-src 'self' 'unsafe-inline' https://challenges.cloudflare.com https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: https://*.google-analytics.com https://www.googletagmanager.com; connect-src 'self' https://dason-api.dandaraluciol.workers.dev https://formspree.io https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com; frame-src https://challenges.cloudflare.com; form-action 'self' https://formspree.io; base-uri 'none'; object-src 'none'"
def cta(i, where, cls="", need=""):
    q = f"?need={need}" if need else ""
    return f'<a class="btn mag {cls}" data-cta="{where}" href="{u(i,"contact")}{q}">{U["cta"][i]}</a>'
def logo(i): return f'<a class="logo" href="{u(i)}" aria-label="DASON, {U["home"][i]}"><i>D</i>ason<b>.</b></a>'
def langs(i, slug):
    N = ["PT","EN","ES"]; full = ["Português","English","Español"]
    return f'<div class="langs" role="group" aria-label="{U["lang"][i]}">' + "".join(f'<span aria-current="true"><span class="vh">{full[k]} </span>{N[k]}</span>'.replace("<span class=\"vh\">"+full[k]+" </span>","") if k==i else f'<a href="{u(k,slug)}" hreflang="{HL[k]}" lang="{HL[k]}" aria-label="{full[k]}">{N[k]}</a>' for k in range(3)) + "</div>"
def crumbs(i, tr):
    li = "".join(f'<li><a href="{u(i,s)}">{n}</a></li>' if s is not None else f'<li><span aria-current="page">{n}</span></li>' for n,s in tr)
    return f'<nav class="bc" aria-label="{U["bc"][i]}"><ol>{li}</ol></nav>'
def bcld(i, tr, slug): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":SITE+u(i,slug if s is None else s)} for k,(n,s) in enumerate(tr)]}
def faqld(q, i): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a[i],"acceptedAnswer":{"@type":"Answer","text":b[i]}} for a,b in q]}
ORG = {"@type":"Organization","@id":SITE+"/#org","name":"DASON","legalName":"DASON LTDA","url":SITE+"/","email":"contato@dasontech.dev","taxID":"61.076.954/0001-72","logo":{"@type":"ImageObject","url":SITE+"/icon-512.png","width":512,"height":512},"image":SITE+"/og-image.png","sameAs":["https://www.instagram.com/dasontech/"],"address":{"@type":"PostalAddress","addressCountry":"BR"},"areaServed":[{"@type":"Country","name":"Brazil"},{"@type":"Country","name":"Portugal"}],"knowsLanguage":["pt","en","es"]}
def org(i): return dict(ORG, description=X.A["d"][i], slogan=U["pos"][i], contactPoint={"@type":"ContactPoint","contactType":"sales","email":"contato@dasontech.dev","availableLanguage":["Portuguese","English","Spanish"]})
def page(i, slug, title, desc, body, ld=None, dark=False, index=True, final=True, bar=True, cur=None, txt=None, home=False, ig=True):
    url = SITE+u(i,slug); g = [org(i), {"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"DASON","inLanguage":["pt-BR","en","es"],"publisher":{"@id":SITE+"/#org"}}] + (ld or [])
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE+u(k,slug)}">' for h,k in [("pt",0),("en",1),("es",2),("x-default",0)]) if index else ""
    og = f'{SITE}/og-image{["","-en","-es"][i]}.png'
    head = f'''<!doctype html>
<html lang="{HL[i]}"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{'' if index else '<meta name="robots" content="noindex,follow">'}<link rel="canonical" href="{url}">{alt}
<link rel="icon" href="/favicon.ico?v={VER}" sizes="48x48"><link rel="icon" type="image/png" href="/icon-192.png?v={VER}" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v={VER}"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="{'#0A0A0B' if dark else '#FFFFFF'}">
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
    fin = f'''<section class="sec gk fin" data-th="d" aria-labelledby="fin-h"><div class="wrap"><h2 id="fin-h" class="ln"><span class="script">{FIN["s"][i]}</span>{FIN["h"][i]}</h2><p class="lead rv">{FIN["p"][i]}</p><div class="acts rv" style="margin-top:0">{cta(i,"final")}</div></div></section>''' if final else ""
    ft = f'''</main><footer class="ft" data-th="d"><div class="wrap"><div class="ft-g"><div>{logo(i)}<p>{U["pos"][i]}</p><p class="small">{U["brazil"][i]}</p></div>
<nav aria-label="{U["company"][i]}"><h2>{U["company"][i]}</h2><ul><li><a href="{u(i,"solutions")}">{U["sol"][i]}</a></li><li><a href="{u(i,"projects")}">{U["proj"][i]}</a></li><li><a href="{u(i,"about")}">{U["about"][i]}</a></li><li><a href="{u(i,"contact")}">{U["contact"][i]}</a></li></ul></nav>
<nav aria-label="{U["legal"][i]}"><h2>{U["legal"][i]}</h2><ul><li><a href="{u(i,"legal-notice")}">{U["notice"][i]}</a></li><li><a href="{u(i,"privacy")}">{U["priv"][i]}</a></li><li><a href="{u(i,"cookies")}">{U["cook"][i]}</a></li><li><a href="{u(i,"terms")}">{U["terms"][i]}</a></li><li><a href="{u(i,"legal")}">{U["docs"][i]}</a></li><li><button type="button" data-ck-open>{U["ckp"][i]}</button></li></ul></nav>
<div class="soc"><h2>{U["follow"][i]}</h2><ul><li><a href="mailto:contato@dasontech.dev">{ML}contato@dasontech.dev</a></li><li><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener" aria-label="Instagram: @dasontech">{IG}@dasontech</a></li><li><a href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok: @dasontech">{TK}@dasontech</a></li></ul></div></div>
<div class="ft-b"><span>DASON LTDA</span><span>CNPJ 61.076.954/0001-72</span><span>{T("Brasil","Brazil","Brasil")[i]}</span>{langs(i,slug if slug!="404" else "")}</div></div></footer>
<button type="button" class="top" aria-label="{U["top"][i]}"><span aria-hidden="true">↑</span></button>'''
    if bar: ft += f'<aside class="bar" aria-label="{U["contact"][i]}"><a class="btn inv" data-cta="mobile-bar" href="{u(i,"contact")}">{U["ctas"][i]}</a></aside>'
    if ig: ft += f'<aside class="ig" hidden aria-label="{U["ph"][i]}"><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener">{IG}<div><b>{U["igt"][i]}</b><span>@dasontech</span></div></a><button type="button" aria-label="{U["close"][i]}">×</button></aside>'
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
        t = re.sub(r'(href|src|data-ok|data-d|data-m)="/([^"/][^"]*)?"', lambda m: f'{m[1]}="{up}{m[2] or "index.html"}"', t)
        t = re.sub(r'="((?:\.\./)*)(en|es)/"', r'="\1\2/index.html"', t)
        t = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t); t = t.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"',1)
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p,"w",encoding="utf-8").write(t); PAGES.append(path)

# ------------------------------------------------------------------ demonstrações
def demo(k, i, link=True, idx=None):
    d = DM[k]; D = d
    b = f'<div class="bt"><a class="lnk" data-svc="{d["link"]}" href="{u(i,d["link"])}">{U["know"][i]} {ARR}</a></div>' if link else ""
    tr = ""; v = ""
    if k in ("site","seo"):
        w = DM["site"]["w"][i]; bs = DM["site"]["b"][i]; order = [0,1,2] if k=="site" else [0,2]; st = 0 if k=="site" else 2
        tr = '<div class="chips">' + "".join(f'<button type="button" class="chip" data-s="{n}" aria-pressed="{str(n==st).lower()}">{bs[n]}</button>' for n in order) + "</div>"
        v = f'''<div class="win"><div class="br-b"><i></i><i></i><i></i><span>casaatelie.example</span></div><div class="ws" data-s="{st}"><div class="a w-n"><div><b>{w[0]}</b><span>{w[1]}</span></div></div><div class="a w-h"><div>{w[2]}</div></div><div class="a w-p"><div>{w[3]}</div></div><div class="a w-c"><div>{w[4]}</div></div><div class="a w-i"><svg viewBox="0 0 200 220" preserveAspectRatio="xMidYMax meet" fill="none" stroke="#fff" stroke-width="1.300" aria-hidden="true"><path d="M62 118h76M56 118q0-12 12-12h64q12 0 12 12v26H56zM60 144l-7 44M140 144l7 44M74 144l-3 34M126 144l3 34M64 106V74q0-12 12-12h48q12 0 12 12v32"/><circle cx="100" cy="30" r="9" fill="#fff"/></svg></div><div class="gs"><div class="q">{w[5]}</div><div class="r"><small>casaatelie.example</small><b>{w[6]}</b><p>{w[7]}</p></div><div class="r r2"><small>exemplo.example</small><b>{w[8]}</b></div></div></div></div>'''
        cl = "js-site"
    if k=="crm":
        cols = ["","","",""]
        for n,(c,t) in enumerate(d["cards"]): cols[c] += f'<button type="button" class="card" data-i="{n}" aria-pressed="false"><b>{t[i][0]}</b>{t[i][1]}</button>'
        v = f'<div class="win"><div class="crm" tabindex="0" role="group" aria-label="CRM">' + "".join(f'<div class="col"><h4>{d["cols"][i][n]}<span></span></h4>{cols[n]}</div>' for n in range(4)) + f'</div><div class="cop"><p aria-live="polite"></p><button type="button" class="btn sm">{d["go"][i]}</button></div></div>'
        cl = "js-crm"
    if k=="chat":
        tr = f'<p class="try">{d["t"][i]}</p><div class="chips">' + "".join(f'<button type="button" class="chip" aria-pressed="false">{c["q"]}</button>' for c in d["c"][i]) + "</div>"
        v = f'<div class="win duo"><div class="chat" aria-live="polite"></div><div class="logc"><h4>{d["log"][i]}</h4><ul></ul></div></div>'; cl = "js-chat"
    if k=="proc":
        v = f'<div class="win proc" data-s="0"><div class="sw" role="group" aria-label="{d["h"][i]}">' + "".join(f'<button type="button" data-s="{n}" aria-pressed="{str(n==0).lower()}">{d["b"][i][n]}</button>' for n in (0,1)) + "</div><ol>" + "".join(f'<li class="{"au" if a else "hu"}" style="--i:{n}"><span>{t[i]}</span><small data-0="{d["man"][i]}" data-1="{(d["au"] if a else d["hu"])[i]}">{d["man"][i]}</small></li>' for n,(a,t) in enumerate(d["s"])) + "</ol></div>"; cl = "js-proc"
    if k=="dash":
        s = d["d"][0]
        v = f'<div class="win dash"><div class="row"><h4>{d["t"][i]}</h4><div class="chips">' + "".join(f'<button type="button" class="chip" aria-pressed="{str(n==0).lower()}">{x}</button>' for n,x in enumerate(d["b"][i])) + '</div></div><div class="kp" aria-live="polite">' + "".join(f"<div><b>{s['k'][n]}</b><span>{x}</span></div>" for n,x in enumerate(d["k"][i])) + '</div><div class="bars" aria-hidden="true">' + "".join(f'<i style="--v:{x};--i:{n}"></i>' for n,x in enumerate(s["b"])) + "</div></div>"; cl = "js-dash"
    return f'<div class="demo {cl}" data-demo="{k}"><div class="demo-t"><h3>{d["h"][i]}</h3><p>{d["p"][i]}</p>{tr}{b}</div><div class="demo-v lt">{v}<p class="cap">{U["concept"][i]}</p></div></div>'
def dtxt(i): return {"demo":{"chat":[{"m":c["m"]} for c in DM["chat"]["c"][i]],"crm":{"tips":DM["crm"]["tips"][i],"lead":DM["crm"]["lead"][i],"won":DM["crm"]["won"][i]},"dash":DM["dash"]["d"]}}

# ------------------------------------------------------------------ blocos
PL = ['<rect width="300" height="210" fill="#1d1d20"/><g fill="none" stroke="#8d8d95"><path d="M20 168h260M20 128h260M20 88h260" stroke-width=".5"/><path d="M20 158l34-20 34 10 34-34 34 12 34-32 34 8 56-46" stroke="#fff" stroke-width="1.600"/></g><g fill="#fff"><circle cx="280" cy="56" r="4.500"/><rect x="20" y="20" width="58" height="7" rx="3.500"/><rect x="20" y="36" width="34" height="5" rx="2.500" opacity=".5"/></g><g fill="#4a4a50"><rect x="20" y="182" width="80" height="10" rx="3"/><rect x="110" y="182" width="80" height="10" rx="3"/><rect x="200" y="182" width="80" height="10" rx="3"/></g>',
 '<rect width="300" height="210" fill="#6d6d75"/><g fill="#8a8a92"><rect x="16" y="18" width="82" height="174" rx="7"/><rect x="109" y="18" width="82" height="174" rx="7"/><rect x="202" y="18" width="82" height="174" rx="7"/></g><g fill="#fff"><rect x="24" y="40" width="66" height="30" rx="4"/><rect x="24" y="77" width="66" height="30" rx="4"/><rect x="24" y="114" width="66" height="30" rx="4"/><rect x="117" y="40" width="66" height="30" rx="4"/><rect x="117" y="77" width="66" height="30" rx="4"/></g><rect x="210" y="40" width="66" height="30" rx="4" fill="#0a0a0b"/><g fill="#e9e9eb"><rect x="24" y="26" width="30" height="5" rx="2.500"/><rect x="117" y="26" width="36" height="5" rx="2.500"/><rect x="210" y="26" width="26" height="5" rx="2.500"/></g>',
 '<rect width="300" height="210" fill="#c9c9ce"/><g fill="#fff"><rect x="20" y="22" width="150" height="34" rx="17"/><rect x="20" y="110" width="176" height="34" rx="17"/></g><g fill="#0a0a0b"><rect x="146" y="66" width="134" height="34" rx="17"/><rect x="190" y="154" width="90" height="34" rx="17"/></g><g fill="#8d8d95"><rect x="36" y="36" width="104" height="6" rx="3"/><rect x="36" y="124" width="126" height="6" rx="3"/></g><g fill="#fff"><rect x="164" y="80" width="86" height="6" rx="3"/><rect x="208" y="168" width="46" height="6" rx="3"/></g>',
 '<rect width="300" height="210" fill="#fff"/><g fill="#0a0a0b"><circle cx="24" cy="21" r="4"/><rect x="230" y="14" width="50" height="14" rx="7"/><path d="M182 192V98a49 49 0 0 1 98 0v94z"/></g><g fill="#c4c4ca"><rect x="150" y="18.500" width="22" height="5" rx="2.500"/><rect x="180" y="18.500" width="22" height="5" rx="2.500"/><rect x="20" y="128" width="120" height="5" rx="2.500"/><rect x="20" y="139" width="98" height="5" rx="2.500"/></g><text x="19" y="82" font-family="Instrument Serif,serif" font-size="33" fill="#0a0a0b">Dason</text><text x="19" y="112" font-family="Instrument Serif,serif" font-style="italic" font-size="33" fill="#0a0a0b">exemplo</text><rect x="20" y="164" width="76" height="24" rx="12" fill="#0a0a0b"/>']
PL[3] = re.sub(r'<text x="19" y="82".*?</text><text.*?</text>','<g fill="#0a0a0b"><rect x="20" y="58" width="132" height="17" rx="3"/><rect x="20" y="84" width="104" height="17" rx="3"/></g>',PL[3])
def stack(): return '<div class="scene" aria-hidden="true"><div class="stack">' + "".join(f'<div class="pl" style="--k0:{n}"><svg viewBox="0 0 300 210" preserveAspectRatio="none">{s}</svg></div>' for n,s in enumerate(PL)) + '<div class="axis"></div></div></div>'
def steps(i, h="h3"): return '<ol class="steps">' + "".join(f"<li><{h}>{a[i]}</{h}><p>{b[i]}</p></li>" for a,b in STEPS) + "</ol>"
def faq(q, i): return '<div class="faq">' + "".join(f"<details><summary>{a[i]}</summary><p>{b[i]}</p></details>" for a,b in q) + "</div>"
def tri(l, i): return '<ul class="tri">' + "".join(f'<li class="rv" style="--d:{n*.08:.2f}s"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for n,(a,b) in enumerate(l)) + "</ul>"
def project(i, full=False):
    s = X.P["s"]; k = s[0]; h = "h2" if full else "h3"
    chips = '<div class="chips lt">' + "".join(f'<button type="button" class="chip" aria-pressed="{str(n==0).lower()}" data-d="/assets/cases/fel-d{a}.webp" data-m="/assets/cases/fel-m{a}.webp" data-dalt="{e(alt[i])}" data-malt="">{b[i]}</button>' for n,(a,b,alt) in enumerate(s)) + "</div>"
    facts = '<dl class="facts">' + "".join(f"<div><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in X.P["f"]) + "</dl>"
    return f'''<article class="proj" data-shots><div class="rv"><a class="shot" data-cur="{U["explore"][i]}" href="https://felicitapilates.com.br" target="_blank" rel="noopener" aria-label="{X.P["visit"][i]}: {X.P["n"]} {X.P["nt"][i]}"><div class="dsk"><img src="/assets/cases/fel-d{k[0]}.webp" width="1280" height="800" alt="{e(k[2][i])}" loading="{"eager" if full else "lazy"}" decoding="async"></div><div class="mob"><img src="/assets/cases/fel-m{k[0]}.webp" width="540" height="1169" alt="" loading="lazy" decoding="async"></div></a>{chips}</div>
<div class="rv" style="--d:.12s"><{h} style="font-family:var(--serif)">{X.P["n"]}</{h}><p class="small" style="margin-top:10px">{X.P["seg"][i]}</p>{facts}<div class="acts" style="margin-top:18px"><a class="lnk" href="https://felicitapilates.com.br" target="_blank" rel="noopener">{X.P["visit"][i]} <span class="vh">{X.P["nt"][i]}</span><i aria-hidden="true">↗</i></a>{"" if full else f'<a class="lnk" href="{u(i,"projects")}">{X.P["more"][i]} {ARR}</a>'}</div></div></article>'''
def inv(i, keys):
    li = ""
    for k in keys:
        n,a,b,c,d = PRICE[k]; f = X.SOL["frm"][i]; mo = X.SOL["mo"][i]
        x = f'<span><small>{X.SOL["imp"][i]}, {f}</small><br><span data-br="{a}" data-pt="{b}">{a}</span></span>' if a else f'<span><small>{X.SOL["imp"][i]}</small><br>{X.SOL["nomo"][i]}</span>'
        y = f'<span><small>{X.SOL["mon"][i]}, {f}</small><br><span data-br="{c+mo}" data-pt="{d+mo}">{c+mo}</span></span>' if c else f'<span><small>{X.SOL["mon"][i]}</small><br>{X.SOL["one"][i]}</span>'
        li += f"<li><b>{n[i]}</b>{x}{y}</li>"
    return f'<div class="mkt" role="group" aria-label="{X.SOL["mk"][i]}"><button type="button" data-m="br" aria-pressed="true">{X.SOL["br"][i]}</button><button type="button" data-m="pt" aria-pressed="false">{X.SOL["pt"][i]}</button></div><ul class="inv">{li}</ul>'.replace('data-m="br"','data-m="br"')
def ph(i, tr, h1, lead="", cls="", after=""): return f'<section class="ph {cls}" data-th="{"d" if cls in ("gk","g900") else "l"}"><div class="pd" aria-hidden="true"></div><div class="wrap">{crumbs(i,tr)}<h1>{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{after}</div></section>'

for i in range(3):
    H = X.HOME; hm = (U["home"][i],"")
    # ---- início
    nb = "".join(f'<button type="button" role="tab" id="nt-{k}" data-need="{k}" aria-controls="np-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t,_,_) in enumerate(H["needs"]))
    np = "".join(f'<div class="np" role="tabpanel" id="np-{k}" aria-labelledby="nt-{k}"{"" if n==0 else " hidden"}><p>{p[i]}</p><ul>' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}">{SVC[s]["n"][i]}<span aria-hidden="true">→</span></a></li>' for s in l) + f'</ul><div class="acts">{cta(i,"need-"+k,"",k)}</div></div>' for n,(k,_,p,l) in enumerate(H["needs"]))
    pts = " ".join(f"{12+n*27},{200-n*20-(26 if n%2 else 0)}" for n in range(9))
    gly = '<svg class="glyph" viewBox="0 0 240 240" data-s="0" aria-hidden="true"><path class="gl1" pathLength="1" d="M' + pts.replace(" "," L") + '"/><path class="gl2" pathLength="1" d="M24 24H216V120H24V216H216V120M24 24V216M120 24V216M216 24V120"/>' + "".join(f'<circle r="6" style="--i:{n}"/>' for n in range(9)) + "</svg>"
    dt = "".join(f'<button type="button" role="tab" id="dt-{k}" aria-controls="d-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t) in enumerate(DM["tabs"]))
    dp = "".join(f'<div role="tabpanel" id="d-{k}" aria-labelledby="dt-{k}"{"" if n==0 else " hidden"}>{demo(k,i)}</div>' for n,(k,_) in enumerate(DM["tabs"]))
    order = [(3,0),(2,1),(1,2),(0,3)]
    body = f'''<section class="hero" data-th="l"><div class="hero-s"><div class="orb" aria-hidden="true"></div><div class="wrap hero-in"><h1>{H["h1"][i]}</h1><p class="lead">{H["lead"][i]}</p><div class="acts">{cta(i,"hero")}<a class="lnk" href="{u(i,"solutions")}">{U["allsol"][i]} {ARR}</a></div></div>{stack()}<div class="layers" role="group" aria-label="{H["layl"][i]}">{"".join(f'<button type="button" data-k="{k}" aria-pressed="false">{H["layers"][i][n]}</button>' for k,n in order)}</div></div></section>
<section class="sec gk need" data-th="d" aria-labelledby="need-h"><div class="spot" aria-hidden="true"></div><div class="wrap"><div class="head"><h2 id="need-h" class="ln">{H["nh"][i]}</h2><p class="lead rv">{H["nl"][i]}</p></div><div class="need-g"><div class="need-t rv" role="tablist" aria-orientation="vertical" aria-labelledby="need-h">{nb}</div><div class="need-p rv">{gly}{np}</div></div></div></section>
<section class="sec g100" id="demo" data-th="l" aria-labelledby="demo-h"><div class="wrap"><div class="head"><h2 id="demo-h" class="ln">{H["dh"][i]}</h2><p class="lead rv">{H["dl"][i]}</p></div><div class="tabs" role="tablist" aria-label="{DM["tl"][i]}"><span class="ind" aria-hidden="true"></span>{dt}</div>{dp}</div></section>
<section class="sec" data-th="l" aria-labelledby="proj-h"><div class="wrap"><div class="head"><h2 id="proj-h" class="ln">{H["ph"][i]}</h2><p class="lead rv">{H["pl"][i]}</p></div>{project(i)}</div></section>
<section class="sec g900" data-th="d" aria-labelledby="mtd-h"><div class="wrap mtd"><div class="mtd-l"><h2 id="mtd-h" class="ln">{H["mh"][i]}</h2><p class="lead rv" style="margin-top:24px">{H["ml"][i]}</p><div class="acts rv">{cta(i,"method")}</div></div>{steps(i)}</div></section>
<section class="sec" data-th="l" aria-labelledby="dif-h"><div class="wrap"><h2 id="dif-h" class="ln" style="max-width:12em">{H["xh"][i]}</h2><ul class="difs">{"".join(f'<li class="rv"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for a,b in H["difs"])}</ul></div></section>
<section class="sec g100" data-th="l" aria-labelledby="faq-h"><div class="wrap faqg"><h2 id="faq-h" class="ln">{H["fh"][i]}</h2>{faq(H["faq"],i)}</div></section>'''
    page(i,"index",H["title"][i],H["desc"][i],body,[faqld(H["faq"],i)],home=True,txt=dtxt(i))
    # ---- soluções
    S = X.SOL; tr = [hm,(U["sol"][i],None)]; fr = ""
    for n,(k,(nm,q,_)) in enumerate(FRONT.items()):
        fr += f'<section class="sec {["","g100","gk"][n]}" id="{k}" data-th="{"d" if n==2 else "l"}" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap front"><div><h2 class="ln">{nm[i]}</h2><p class="q">{q[i]}</p></div><ul class="svc">' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}"><h3>{v["n"][i]}</h3><p>{v["l"][i]}</p>{ARR}</a></li>' for s,v in SVC.items() if v["f"]==k or (k=="sales" and s=="ai-agents-automation" and False)) + "</ul></div></section>"
    pk = "".join(f'<li class="pack rv"><h3>{a[i]}</h3><p>{b[i]}</p><p class="bo">{c[i]}</p></li>' for a,b,c in S["packs"])
    body = ph(i,tr,S["h1"][i],S["lead"][i],"g900") + fr + f'''<section class="sec g100" data-th="l" aria-labelledby="pk-h"><div class="wrap"><div class="head"><h2 id="pk-h" class="ln">{S["kh"][i]}</h2><p class="lead rv">{S["kl"][i]}</p></div><ul class="packs">{pk}</ul><p class="small" style="margin-top:22px;max-width:80ch">{S["kn"][i]}</p></div></section>
<section class="sec" id="investment" data-th="l" aria-labelledby="in-h"><div class="wrap"><div class="head" style="margin-bottom:44px"><h2 id="in-h" class="ln">{S["ih"][i]}</h2><p class="lead rv">{S["il"][i]}</p></div>{inv(i,["lp","site","shop","seol","seoc","crm","auto","agent"])}<p class="small" style="margin-top:20px;max-width:70ch">{S["more"][i]}</p>{tri(S["tri"],i)}<div class="acts" style="margin-top:44px">{cta(i,"pricing")}</div></div></section>'''
    page(i,"solutions",S["title"][i],S["desc"][i],body,[bcld(i,tr,"solutions"),{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"url":SITE+u(i,s),"name":v["n"][i]} for n,(s,v) in enumerate(SVC.items())]}],dark=True)
    # ---- páginas de solução
    for s,v in SVC.items():
        tr = [hm,(U["sol"][i],"solutions"),(v["n"][i],None)]
        pr = f'<section class="sec g50" data-th="l" aria-labelledby="iv-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><div class="head" style="margin-bottom:36px"><h2 id="iv-h" class="ln">{S["inv"][i]}</h2><p class="small">{S["il"][i]}</p></div>{inv(i,v["price"])}</div></section>' if v["price"] else ""
        body = ph(i,tr,v["h1"][i],"","gk",f'<div class="acts">{cta(i,"service-hero")}</div>'.replace('contact.html"',f'contact.html?s={s}"')) + f'''<section class="sec" data-th="l"><div class="wrap"><h2 class="vh">{S["what"][i]}</h2><p class="def rv">{v["d"][i]}</p><div class="two" style="margin-top:clamp(50px,7vw,110px)"><div class="rv"><h3 style="margin-bottom:16px">{S["when"][i]}</h3><ul class="ticks no">{"".join(f"<li>{x}</li>" for x in v["fit"][i])}</ul></div><div class="rv" style="--d:.1s"><h3 style="margin-bottom:16px">{S["incl"][i]}</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in v["inc"][i])}</ul></div></div></div></section>
<section class="sec g100 sdemo" data-th="l" aria-labelledby="sd-h" style="padding-block:clamp(60px,8vw,120px)"><div class="wrap"><h2 id="sd-h" class="ln" style="margin-bottom:36px">{S["see"][i]}</h2>{demo(v["demo"],i,False)}</div></section>{pr}
<section class="sec" data-th="l"><div class="wrap faqg"><div><h2 class="ln">{H["fh"][i]}</h2><h3 style="margin:44px 0 6px;font-size:1.5rem">{S["rel"][i]}</h3>{"".join(f'<div><a class="lnk" data-svc="{r}" href="{u(i,r)}">{SVC[r]["n"][i]} {ARR}</a></div>' for r in v["rel"])}</div>{faq(v["faq"],i)}</div></section>'''
        page(i,s,v["title"][i],v["desc"][i],body,[bcld(i,tr,s),{"@type":"Service","name":v["n"][i],"description":v["d"][i],"serviceType":v["n"][i],"url":SITE+u(i,s),"provider":{"@id":SITE+"/#org"},"areaServed":ORG["areaServed"]},faqld(v["faq"],i)],dark=True,txt=dtxt(i))
    # ---- projetos
    Q = X.P; tr = [hm,(U["proj"][i],None)]
    body = ph(i,tr,H["ph"][i],Q["lead"][i],"g100") + f'''<section class="sec" data-th="l" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">{project(i,True)}</div></section>
<section class="sec g900" data-th="d" aria-labelledby="ig-h"><div class="wrap ba"><div><h2 id="ig-h" class="ln" style="font-size:clamp(2.1rem,3.900vw,3.900rem)">{Q["bh"][i]}</h2><p class="lead rv" style="margin-top:24px">{Q["bp"][i]}</p></div><div class="rv"><div class="cmp"><img src="/assets/cases/ig-before.webp" width="640" height="1304" alt="{Q["b1"][i]}" loading="lazy"><img class="af" src="/assets/cases/ig-after.webp" width="640" height="811" alt="{Q["b2"][i]}" loading="lazy"><input type="range" min="0" max="100" value="50" aria-label="{Q["sl"][i]}"><span class="hd2" aria-hidden="true">↔</span></div><div class="cmpl" style="color:var(--n300)"><span>{Q["b1"][i]}</span><span>{Q["b2"][i]}</span></div></div></div></section>'''
    page(i,"projects",Q["title"][i],Q["desc"][i],body,[bcld(i,tr,"projects"),{"@type":"CreativeWork","name":Q["n"],"url":"https://felicitapilates.com.br","creator":{"@id":SITE+"/#org"},"description":Q["f"][1][1][i],"image":SITE+"/assets/cases/fel-d1.webp"}])
    # ---- sobre
    Z = X.A; tr = [hm,(U["about"][i],None)]
    body = ph(i,tr,Z["h1"][i],"","") + f'''<section class="sec" data-th="l" style="padding-top:0"><div class="wrap"><p class="def rv">{Z["d"][i]}</p></div></section>
<section class="sec gk" data-th="d" aria-labelledby="c-h"><div class="wrap"><h2 id="c-h" class="ln">{Z["ch"][i]}</h2>{tri(Z["c"],i)}</div></section>
<section class="sec g100" data-th="l" aria-labelledby="p-h"><div class="wrap"><h2 id="p-h" class="ln">{Z["ph"][i]}</h2>{tri(Z["p"],i)}</div></section>
<section class="sec g900" id="metodo" data-th="d" aria-labelledby="m-h"><div class="wrap mtd"><div class="mtd-l"><h2 id="m-h" class="ln">{H["mh"][i]}</h2><p class="lead rv" style="margin-top:24px">{H["ml"][i]}</p><div class="acts rv"><a class="lnk" href="{u(i,"contracting")}">{legal.base(i,"contracting",REPO)[0]} {ARR}</a></div></div>{steps(i)}</div></section>
<section class="sec" data-th="l" aria-labelledby="e-h"><div class="wrap two"><h2 id="e-h" class="ln">{Z["eh"][i]}</h2><dl class="dl">{"".join(f"<div><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in Z["e"])}<div><dt>{C["email"][i]}</dt><dd><a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></dd></div></dl></div></section>'''
    page(i,"about",Z["title"][i],Z["desc"][i],body,[bcld(i,tr,"about"),{"@type":"AboutPage","url":SITE+u(i,"about"),"about":{"@id":SITE+"/#org"}}])
    # ---- contato
    tr = [hm,(U["contact"][i],None)]; opt = f'<small>({C["opt"][i]})</small>'
    so = f'<option value="">{C["ch"][i]}</option><option value="unsure" data-front="Ainda não sei" data-pt="Ainda não sei">{C["un"][i]}</option>'
    for k,(nm,_,f) in FRONT.items(): so += f'<optgroup label="{nm[i]}"><option value="{k}" data-front="{f}" data-pt="{f}: quer ajuda para escolher">{nm[i]}: {C["gen"][i]}</option>' + "".join(f'<option value="{s}" data-front="{f}" data-pt="{e(v["n"][0])}">{v["n"][i]}</option>' for s,v in SVC.items() if v["f"]==k) + "</optgroup>"
    form = f'''<form id="lead" novalidate aria-label="{C["fh"][i]}" data-ok="{u(i,"thanks")}"><div class="fg"><div class="fd full"><label for="f-s">{C["so"][i]}</label><select id="f-s" name="solution" required>{so}</select></div>
<div class="fd full"><label for="f-m">{C["msg"][i]}</label><textarea id="f-m" name="message" required maxlength="3000"></textarea></div>
<div class="fd"><label for="f-n">{C["name"][i]}</label><input id="f-n" name="name" autocomplete="name" required maxlength="120"></div><div class="fd"><label for="f-e">{C["email"][i]}</label><input id="f-e" name="email" type="email" inputmode="email" autocomplete="email" required maxlength="160"></div>
<div class="fd"><label for="f-c">{C["co"][i]} {opt}</label><input id="f-c" name="company" autocomplete="organization" maxlength="160"></div><div class="fd"><label for="f-p">{C["country"][i]}</label><select id="f-p" name="country" required><option value="">{C["ch"][i]}</option>{"".join(f'<option value="{a}">{b[i]}</option>' for a,b in C["cs"])}</select></div>
<div class="fd full"><label for="f-b">{C["bud"][i]} {opt}</label><select id="f-b" name="budget"><option value="">{C["nb"][i]}</option>{"".join(f'<option value="{b}" data-c="{a}">{t[i]}</option>' for a,b,t in C["b"])}</select></div>
<div class="fd full"><label class="ck"><input type="checkbox" name="consent" required><span>{C["ck"][i].replace("{privacy}",u(i,"privacy"))}</span></label></div></div>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><div class="fts"></div><p id="ferr" class="er" role="alert" tabindex="-1" hidden style="margin-top:20px"></p><div class="acts"><button type="submit" class="btn">{C["send"][i]}</button></div></form>'''
    body = f'''<section class="ct"><div class="ct-l" data-th="d"><div>{crumbs(i,tr)}<h1>{C["h1"][i]}</h1><p class="lead">{C["lead"][i]}</p><ol class="nx">{"".join(f"<li>{x}</li>" for x in C["st"][i])}</ol><p class="small" style="margin-top:34px">{C["or_"][i]}<br><a style="color:#fff;font-size:1.1rem;display:inline-flex;min-height:44px;align-items:center" href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></p></div></div><div class="ct-r" data-th="l">{form}</div></section>'''
    page(i,"contact",C["title"][i],C["desc"][i],body,[bcld(i,tr,"contact"),{"@type":"ContactPage","url":SITE+u(i,"contact")}],final=False,bar=False,ig=False,txt={"form":C["er"][i]})
    # ---- agradecimento e 404
    body = f'<section class="sec gk" data-th="d" style="min-height:100svh;display:grid;align-items:center"><div class="wrap"><p class="script" style="font-size:clamp(2rem,4vw,3.600rem);color:var(--n200)">{TH["s"][i]}</p><h1 style="margin-top:14px">{TH["h1"][i]}</h1><p class="lead" style="margin-top:26px">{TH["p"][i]}</p><div class="acts"><a class="btn" href="{u(i)}">{TH["b"][i]}</a><a class="lnk" href="{u(i,"projects")}">{TH["v"][i]} {ARR}</a></div></div></section>'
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
INDEXED = ["index","solutions",*SVC,"projects","about","contact",*legal.SLUGS]
def redir(path, target):
    write(path, f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>DASON</title><link rel="canonical" href="{SITE}{target.split("#")[0]}"><meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}"+(location.search||""))</script></head><body><p><a href="{target}">DASON</a></p></body></html>')
OLD = {"diagnostic":"contact","how-we-work":"about","sales-copilot":"crm-sales-management","ai-customer-service":"ai-agents-automation","landing-pages-online-stores":"website-design","brand-content-design":"solutions","video-editing-production":"solutions"}
if not PREVIEW:
    for i in range(3):
        for a,b in OLD.items(): redir(LP[i]+a+".html", u(i,b))
    for s in INDEXED+["thanks"]+list(OLD): redir("pt/"+s+".html", u(0,OLD.get(s,s)))
    day = datetime.date.today().isoformat(); sm = ""
    for s in INDEXED:
        for i in range(3): sm += f"<url><loc>{SITE+u(i,s)}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE+u(k,s)}"/>' for h,k in [("pt",0),("en",1),("es",2),("x-default",0)]) + f"<lastmod>{day}</lastmod></url>\n"
    open(REPO+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+sm+"</urlset>\n")
    open(REPO+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nSitemap: {SITE}/sitemap.xml\n")
    open(REPO+"/manifest.webmanifest","w").write(json.dumps({"name":"DASON","short_name":"DASON","lang":"pt-BR","start_url":"/","display":"browser","background_color":"#FFFFFF","theme_color":"#0A0A0B","icons":[{"src":f"/icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]},indent=1))
A = os.path.join(OUT,"assets"); os.makedirs(A,exist_ok=True)
esb = shutil.which("esbuild") or os.path.join(HERE,"..","..","esb","node_modules",".bin","esbuild")
for f in ("site.css","site.js","assistant.css","assistant.js"):
    t = open(os.path.join(HERE,f),encoding="utf-8").read()
    if os.path.exists(esb): t = subprocess.run([esb,"--minify","--loader="+f.split(".")[-1]],input=t,capture_output=True,text=True,check=True).stdout
    if PREVIEW: t = t.replace("url(/fonts/","url(../fonts/").replace('url("/fonts/','url("../fonts/')
    open(os.path.join(A,f),"w",encoding="utf-8").write(t)
cfg = {"api":"https://dason-api.dandaraluciol.workers.dev","sitekey":"0x4AAAAAAGi_FwOevJTuWXDX","ga4":GA4}
if PREVIEW: cfg = {"api":"","sitekey":"","ga4":"G-PREVIA","preview":1}
open(os.path.join(A,"config.js"),"w").write("window.DASON_CFG="+json.dumps(cfg)+";")
if PREVIEW:
    for x in ("fonts","assets/cases"): shutil.copytree(os.path.join(REPO,x),os.path.join(OUT,x),dirs_exist_ok=True)
    for x in ("favicon.ico","icon-192.png","icon-512.png","apple-touch-icon.png","manifest.webmanifest"): shutil.copy(os.path.join(REPO,x),OUT)
print(len(PAGES),"páginas em",OUT)
