#!/usr/bin/env python3
"""Gera o site da DASON em PT (raiz), EN (/en/) e ES (/es/).
   python3 _build/build.py             site final, na raiz do repositório
   python3 _build/build.py --preview D  prévia com caminhos relativos e envio simulado, na pasta D
   Nunca edite o HTML gerado. Textos: content.py e legal.py. Visual: site.css. Comportamento: site.js."""
import os, re, sys, json, html, shutil, subprocess, datetime
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
from content import *; import content as X, legal, demos, cases as CS, offers as OX, presence as PR
import vitrine as VT
PREVIEW = "--preview" in sys.argv
CLEAN = "--cloudflare" in sys.argv  # Cloudflare: endereços sem .html, 301 e cabeçalhos de segurança
OUT = os.path.abspath(sys.argv[sys.argv.index("--preview" if PREVIEW else "--cloudflare")+1]) if PREVIEW or CLEAN else REPO
LIVE = True       # felicitapilates.com.br no ar, conferido em 24/12/2026. False volta a ocultar os links para o site do cliente.
GA4 = "G-KV01H1KR00"          # ID de medição (G-XXXXXXX). Vazio = sem medição e sem aviso de cookies.
TIKTOK = "https://www.tiktok.com/@dasontech"
SITE = "https://dasontech.dev"; VER = __import__("hashlib").md5(b"".join(open(os.path.join(HERE,x),"rb").read() for x in ("site.css","sistema.css","vitrine.css","direcao.css","contato.css","site.js","assistant.css","assistant.js"))+b"I").hexdigest()[:10]  # muda sempre que o código muda: o navegador nunca mistura versões
LP = ["", "en/", "es/"]; HL = ["pt-BR","en","es"]; e = html.escape
def strip(s): return html.unescape(re.sub(r"<[^>]+>","",s))
def u(i, p=""): return "/"+LP[i]+("" if p in ("","index") else p+("" if CLEAN else ".html"))
ARR = '<i aria-hidden="true">→</i>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.1" cy="6.9" r=".9" fill="currentColor" stroke="none"/></svg>'
TK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><path d="M14 3h2.9c.3 2.3 1.7 3.8 4.1 4v3c-1.600 0-2.900-.5-4-1.300v6.500a5.900 5.900 0 1 1-5.900-5.900c.4 0 .7 0 1 .1v3.100a2.800 2.800 0 1 0 1.900 2.700z"/></svg>'
ML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="2.8" y="5" width="18.4" height="14" rx="3"/><path d="M3.500 7l8.500 6.200L20.500 7"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
WAPP = "34623515972"  # WhatsApp oficial: só algarismos, com o código do país
def wapp(i, slug):
    """Botão do WhatsApp. Nas páginas de solução, a mensagem já leva o nome da solução (X.WAT["s"] nas demais)."""
    msg = X.WAT["m"][i]+(strip(info(slug)["n"][i]) if slug in SVCP else X.WAT["s"][i])
    return f'<aside class="wa" aria-label="WhatsApp"><a data-cta="whatsapp" href="https://wa.me/{WAPP}?text={quote(msg,safe="")}" target="_blank" rel="noopener noreferrer" aria-label="{X.WAT["l"][i]} {X.WAT["a"][i]}"><i>{WA}</i><span aria-hidden="true"><b>{X.WAT["l"][i]}</b></span></a></aside>'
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
def org(i): return dict(ORG, description=X.A["d"][i], disambiguatingDescription=X.A["dis"][i], slogan=U["pos"][i], knowsAbout=[v["n"][i] for v in SVC.values()], hasOfferCatalog={"@type":"OfferCatalog","name":U["sol"][i],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":v["n"][i],"alternateName":v["tec"][i],"url":SITE+u(i,s)}} for s,v in SVC.items()]}, contactPoint={"@type":"ContactPoint","contactType":"sales","email":"contato@dasontech.dev","availableLanguage":["Portuguese","English","Spanish"]})
def offers(keys):
    num = lambda s: int(re.sub(r"[^0-9]","",s)); o = []
    for k in keys:
        n,a,z,c,d = PRICE[k]
        for v,cur,mon in ((a,"BRL",0),(z,"EUR",0)) if a else ((c,"BRL",1),(d,"EUR",1)):
            o.append({"@type":"Offer","name":n[0],"priceCurrency":cur,"eligibleRegion":{"@type":"Country","name":"BR" if cur=="BRL" else "PT"},"priceSpecification":dict({"@type":"UnitPriceSpecification" if mon else "PriceSpecification","minPrice":num(v),"priceCurrency":cur}, **({"unitCode":"MON"} if mon else {}))})
    return o
def page(i, slug, title, desc, body, ld=None,  dark=False, index=True, final=True, bar=True, cur=None, txt=None, home=False, ig=True):
    if slug in SVCP or slug in ("index","solutions","calculator"): body = gloss(i,body); txt = {**(txt or {}),"gl":gtx(i)}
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
<script>(function(){{var h=document.documentElement;h.classList.add("js");setTimeout(function(){{if(!window.__dason)h.classList.remove("js")}},3500);}})()</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script></head>
<body data-page="{slug}"><a class="skip" href="#main">{U["skip"][i]}</a>'''
    svcs = "".join(f'<a href="{u(i,s)}"{" aria-current=page" if s==slug else ""}><b>{info(s)["n"][i]}</b><span>{info(s)["l"][i]}</span></a>' for s in SVCP)
    cs = " here" if (slug in SVCP or slug=="solutions") else ""
    ac = lambda s: ' aria-current="page"' if s==slug else ""
    head += f'''<header class="hd{' on-dark' if dark else ''}"><div class="wrap hd-in">{logo(i)}<nav class="nav" aria-label="{U["menu"][i]}"><ul><li class="dd"><button type="button" class="dd-b{cs}" aria-expanded="false" aria-controls="ddp">{U["sol"][i]}<svg viewBox="0 0 10 6" fill="none" stroke="currentColor" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><div class="dd-p" id="ddp">{svcs}<a class="all" href="{u(i,"solutions")}"><b>{U["allsol"][i]} →</b></a></div></li><li><a href="{u(i,"calculator")}"{ac("calculator")}>{X.CALC["nav"][i]}</a></li><li><a href="{u(i,"projects")}"{ac("projects")}>{U["proj"][i]}</a></li><li><a href="{u(i,"about")}"{ac("about")}>{U["about"][i]}</a></li></ul></nav>{langs(i,slug if slug!="404" else "")}<a class="btn sm hdc" data-cta="header" href="{u(i,"contact")}">{U["contact"][i]}</a><button type="button" class="mb" aria-expanded="false" aria-controls="mnav" aria-label="{U["openm"][i]}" data-o="{U["openm"][i]}" data-c="{U["closem"][i]}"><i></i><i></i></button></div></header>
<div class="mnav" id="mnav"><nav aria-label="{U["menu"][i]}"><ul class="m1"><li><a href="{u(i,"solutions")}">{U["sol"][i]}</a><div class="m2">{"".join(f'<a href="{u(i,s)}">{info(s)["n"][i]}</a>' for s in SVCP)}</div></li><li><a href="{u(i,"calculator")}">{X.CALC["nav"][i]}</a></li><li><a href="{u(i,"projects")}">{U["proj"][i]}</a></li><li><a href="{u(i,"about")}">{U["about"][i]}</a></li><li><a href="{u(i,"contact")}">{U["contact"][i]}</a></li></ul></nav><div class="bot">{langs(i,slug if slug!="404" else "")}<a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></div></div>
<main id="main">'''
    fin = f'''<section class="sec gk fin{"" if home else " sm"}" data-th="d" aria-labelledby="fin-h"><div class="wrap"><h2 id="fin-h" class="ln">{f"""<span class="script">{FIN["s"][i]}</span>{FIN["h"][i]}""" if home else FIN["p"][i]}</h2><div class="acts rv" style="margin-top:0">{cta(i,"final",s=slug if slug in SVCP else "")}</div></div></section>''' if final else ""
    ft = f'''</main><footer class="ft" data-th="d"><div class="wrap"><div class="ft-g"><div>{logo(i)}<p>{U["pos"][i]}</p></div>
<nav aria-label="{U["company"][i]}"><h2>{U["company"][i]}</h2><ul><li><a href="{u(i,"solutions")}">{U["sol"][i]}</a></li><li><a href="{u(i,"calculator")}">{X.CALC["nav"][i]}</a></li><li><a href="{u(i,"projects")}">{U["proj"][i]}</a></li><li><a href="{u(i,"about")}">{U["about"][i]}</a></li><li><a href="{u(i,"contact")}">{U["contact"][i]}</a></li></ul></nav>
<nav aria-label="{U["legal"][i]}"><h2>{U["legal"][i]}</h2><ul><li><a href="{u(i,"legal-notice")}">{U["notice"][i]}</a></li><li><a href="{u(i,"privacy")}">{U["priv"][i]}</a></li><li><a href="{u(i,"cookies")}">{U["cook"][i]}</a></li><li><a href="{u(i,"terms")}">{U["terms"][i]}</a></li><li><a href="{u(i,"legal")}">{U["docs"][i]}</a></li><li><button type="button" data-ck-open>{U["ckp"][i]}</button></li></ul></nav>
<div class="soc"><h2>{U["follow"][i]}</h2><ul><li><a href="mailto:contato@dasontech.dev">{ML}contato@dasontech.dev</a></li><li><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener" aria-label="Instagram: @dasontech">{IG}@dasontech</a></li><li><a href="{TIKTOK}" target="_blank" rel="noopener" aria-label="TikTok: @dasontech">{TK}@dasontech</a></li></ul></div></div>
<div class="ft-b"><span>DASON LTDA</span><span>CNPJ 61.076.954/0001-72</span>{langs(i,slug if slug!="404" else "")}</div></div><div class="ft-w" aria-hidden="true"><i>D</i>ason.</div></footer>
<button type="button" class="top" aria-label="{U["top"][i]}"><span aria-hidden="true">↑</span></button>'''
    ft += wapp(i,slug)
    if bar: ft += f'<aside class="bar" aria-label="{U["ctas"][i]}"><a data-cta="fixed" aria-label="{U["cta"][i]}" href="{u(i,"contact")}{"?s="+slug if slug in SVCP else ""}"><i aria-hidden="true"></i><span>{U["cta"][i]}</span><b aria-hidden="true">→</b></a></aside>'
    if ig: ft += f'<aside class="ig" hidden aria-label="{U["ph"][i]}"><a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener">{IG}<div><b>{U["igt"][i]}</b><span>{U["igs"][i]}</span></div></a><button type="button" aria-label="{U["close"][i]}">×</button></aside>'
    ft += f'''<div class="ckb" id="ck" role="dialog" aria-label="{U["ckp"][i]}" hidden><div class="l1"><div class="ctx"><h2>{X.CK["h"][i]}</h2><p>{X.CK["p"][i]} <a href="{u(i,"cookies")}">{X.CK["pol"][i]}</a></p></div><div class="bts"><button type="button" data-ck="none">{X.CK["none"][i]}</button><button type="button" data-ck="all">{X.CK["all"][i]}</button><button type="button" class="w2" data-ck="more">{X.CK["more"][i]}</button></div></div>
<div class="l2" hidden><h2 tabindex="-1">{U["ckp"][i]}</h2><p style="margin-bottom:16px"><a href="{u(i,"cookies")}">{X.CK["pol"][i]}</a></p><label><input type="checkbox" checked disabled><span><b>{X.CK["n"][i]}</b>{X.CK["nt"][i]}</span></label><label><input type="checkbox" id="ck-a"><span><b>{X.CK["a"][i]}</b>{X.CK["at"][i]}</span></label><div class="bts"><button type="button" data-ck="none">{X.CK["none"][i]}</button><button type="button" data-ck="save">{X.CK["save"][i]}</button></div></div></div>'''
    if txt: ft += f'<script type="application/json" id="txt">{json.dumps(txt,ensure_ascii=False)}</script>'
    ft += f'<script src="/assets/config.js?v={VER}" defer></script><script src="/assets/assistant.js?v={VER}" defer></script><script src="/assets/site.js?v={VER}" defer></script></body></html>'
    write(LP[i]+(slug if slug else "index")+".html" if slug!="index" else LP[i]+"index.html", head+rhythm(body+fin)+ft)
def _prices():
    """PRICE (listas, dados para o Google) sai de offers.py. Mudou um preço? Mude só lá."""
    P = {}
    for o in OX.OF.values():
        for p in o["plans"]+o.get("fmts",[]): P[p["id"]] = p
    m = lambda v,k: None if not v else (("R$ "+f"{v[0]:,}".replace(",",".")) if k==0 else (f"{v[1]:,}".replace(",",".")+" €"))
    for k,pid in {"gbp":"gbp","ess":"ess","lp":"lp","site":"pro","pre":"pre","shop":"shop","seol":"seol","seoc":"seoc","crm":"crm","auto":"auto","agent":"agent"}.items():
        b,mo = P[pid]["b"],P[pid]["m"]; new = (PRICE[k][0],m(b,0),m(b,1),m(mo,0),m(mo,1))
        if new != tuple(PRICE[k]): print("preço atualizado por offers.py:",k,PRICE[k][1:],"->",new[1:])
        PRICE[k] = new
_prices()
def _combo():
    """As combinações saem da soma dos itens (PR.COMBO)."""
    br = lambda v: "R$ "+f"{v:,}".replace(",","."); eu = lambda v: f"{v:,}".replace(",",".")+" €"
    X.PACKP[:] = [(br(a),eu(b)) for a,b in PR.COMBO]
_combo()
PAGES = []
DV = '<div class="dv wrap" aria-hidden="true"><i></i></div>'
TONE = {"w":("","t50","t100"),"g50":("","t100","t200"),"g100":("","t200","t50"),"g900":("","t800"),"gk":("","t800")}; HEX = {"":None}
def rhythm(b):
    """Nenhum tom se repete em seções vizinhas, e cada seção ganha uma forma da marca (ponto, linha, estrutura) atrás do conteúdo.
       Se duas vizinhas ainda coincidirem, dividem o respiro e uma linha fina."""
    REAL = {"w":"w","g50":"50","g100":"100","g900":"900","gk":"k","t50":"50","t100":"100","t200":"200","t800":"800"}
    last = None; cnt = {}; o = []; k = 0; n = 0
    for m in re.finditer(r'<section class="([^"]*)"([^>]*)>', b):
        c = m[1].split(); g = next((x for x in ("g50","g100","g900","gk","klv","kf","csh","hr","nxt") if x in c), "w"); cls = m[1]; ins = ""
        fixed = "ph" in c or "fin" in c or "byd" in c or g in ("klv","kf","csh","hr","nxt")
        if fixed: now = {"nxt":"900","hr":"100"}.get(g, REAL.get(g,g))
        else:
            for _ in range(3):
                t = TONE[g][cnt.get(g,0)%len(TONE[g])]; cnt[g] = cnt.get(g,0)+1; now = REAL[t or g]
                if now != last: break
            cls += (" "+t) if t else ""
            if now == last and now == "w": cls += " jn"; ins = DV
            if "sec" in c: ins = f'<span class="orn o{n%6}" aria-hidden="true"></span>' + ins; n += 1
        o.append(b[k:m.start()]); k = m.end(); o.append(f'<section class="{cls}"{m[2]}>{ins}'); last = now
    return "".join(o)+b[k:]
def write(path, t):
    if PREVIEW:
        t = t.replace('url(/assets/','url('+'../'*path.count('/')+'assets/')
        up = "../"*path.count("/")
        t = re.sub(r'(href|src|poster|data-src|data-js|data-bin|data-ok|data-d|data-t|data-m)="/([^"/][^"]*)?"', lambda m: f'{m[1]}="{up}{m[2] or "index.html"}"', t)
        t = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="'+m[1].replace('/assets/',up+'assets/')+'"', t)
        t = re.sub(r'(href="(?:\.\./)+)(\?|#)', r'\1index.html\2', t) if up else t
        t = re.sub(r'="((?:\.\./)*)(en|es)/"', r'="\1\2/index.html"', t)
        t = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',t); t = t.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"',1)
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p,"w",encoding="utf-8").write(t); PAGES.append(path)

# ------------------------------------------------------------------ demonstrações
def demo(k, i, link=True): return demos.demo(k,i,u,U["know"][i],CONC[i],ARR,link)
CONC = T("Demonstração","Demo","Demostración")
def dtxt(i): return {"demo":demos.data(i)}
def cost(i): return '<ul class="inv cost">' + "".join(f"<li><b>{a[i]}</b><span>{b[i]}</span><span class=wh>{c[i]}</span></li>" for a,b,c in X.SOL["cost"]) + "</ul>"
def nxt(i, w="when"): return re.sub(r"\b(e-mail)\b", r"<span class=nwr>\1</span>", _nxt(i, w))
def _nxt(i, w): return '<ol class="nx">' + "".join(f"<li><b>{a[i]}</b><span>{b[i]}</span></li>" for a,b in C["st"]) + f'</ol><p class="small wn">{C[w][i]}</p>'
def sectors(i):
    Q = X.SECT; I = Q["i"]
    tb = "".join(f'<button type="button" role="tab" id="st-{k}" data-sect="{k}" aria-controls="sp-{k}" aria-selected="{str(n==0).lower()}" tabindex="{0 if n==0 else -1}">{t[i]}</button>' for n,(k,t,*_) in enumerate(I))
    pn = "".join(f'<div class="sp" role="tabpanel" id="sp-{k}" aria-labelledby="st-{k}"{"" if n==0 else " hidden"}><dl>' + "".join(f"<div><dt>{Q['k'][m][i]}</dt><dd>{x[i]}</dd></div>" for m,x in enumerate((a,b,c))) + f'</dl><div class="acts">{cta(i,"sector-"+k,s=l[0],seg=k)}' + "".join(f'<a class="lnk" data-svc="{z}" href="{u(i,z)}">{info(z)["n"][i]} {ARR}</a>' for z in l[:1]) + "</div></div>" for n,(k,_,_,a,b,c,l) in enumerate(I))
    return f'''<section class="sec" id="setores" data-th="l" aria-labelledby="sect-h"><div class="wrap"><div class="head"><h2 id="sect-h" class="ln">{Q["h"][i]}</h2><p class="lead rv">{Q["l"][i]}</p></div><div class="sct"><div class="sct-t" role="tablist" aria-orientation="vertical" aria-labelledby="sect-h">{tb}</div><div>{pn}<p class="small so">{Q["o"][i]}</p></div></div></div></section>'''

# ------------------------------------------------------------------ blocos
def steps(i, h="h3"): return '<ol class="steps">' + "".join(f"<li><{h}>{a[i]}</{h}><p>{b[i]}</p></li>" for a,b in STEPS) + "</ol>"
def askbox(i): return f'<aside class="askb rv"><b>{X.ASK["h"][i]}</b><p>{X.ASK["p"][i]}</p><div><button type="button" class="btn inv" data-ask="">{X.ASK["a"][i]}</button><a class="lnk" data-cta="faq" href="{u(i,"contact")}">{U["ctas"][i]} {ARR}</a></div></aside>'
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
def kinds(i, c, cls="lt"): return "".join(f'<span class="tag {cls}{" dm" if k not in ("real","site") else ""}">{CS.KIND[k][i]}</span>' for k in c["kinds"])
HOME_N = 4  # quantos projetos a Home mostra; a página Projetos mostra todos
def pcard(i, c, n=0, h="h3", full=False):
    """Cartão do portfólio: mesma proporção em todos. Usado na Home, em Sites e na página Projetos."""
    more = f'<p class="pj-o">{c["one"][i]}</p>' if full else ""
    return f'''<li class="pj rv" style="{KTH(c)};--d:{n%2*.12:.2f}s"><div class="pj-i">{mock(i,c["cover"][0],c["cover"][0],"",None,full and n<2,"(max-width:760px) 78vw, 38vw")}</div><div class="pj-t"><div class="cc-k">{kinds(i,c)}</div><{h}>{c["n"]}</{h}><p class="pj-s">{c["seg"][i]}</p>{more}<a class="lnk" href="{u(i,"projects/"+c["slug"])}" aria-label="{CU["full"][i]}: {c["n"]}">{CU["full"][i]} {ARR}</a></div></li>'''
def pgrid(i, L, h="h3", full=False): return f'<ul class="pjs">{"".join(pcard(i,c,n,h,full) for n,c in enumerate(L))}</ul>'
def bigshot(i, c, eager=False, lazyjs=False, home=False):
    """Tela grande do site de um cliente sobre a cor dele. Usada na abertura e no topo do case."""
    d,m = c["cover"][0], c["cover"][0]; S = lambda n,k,L: ", ".join(f"/assets/cases/{n}-{k}-{SHOT_V}-{w}.webp {w}w" for w in L)
    pre = "data-" if lazyjs else ""; ph1 = ' src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="' if lazyjs else ""
    im = lambda n,k,L,sz,w,h,alt: f'<img{ph1} {pre}src="/assets/cases/{n}-{k}-{SHOT_V}-{L[1]}.webp" {pre}srcset="{S(n,k,L)}" sizes="{sz}" width="{w}" height="{h}" alt="{alt}"{" fetchpriority=high" if eager else ""} decoding="async">'
    return f'<span class="bs-c"><span class="bs-w"><picture>{'<source media="(max-width:900px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">' if home else ""}{im(d,"d",(960,1280,1600,2240),"(max-width:900px) 130vw, 64vw",1280,800,"")}</picture></span></span><span class="bs-p">{im(m,"m",(240,320,480),"(max-width:900px) 62vw, 17vw",320,692,e(c["seg"][i]+": "+c["n"]))}</span>'
def hero(i):
    H = X.HOME; Q = X.HERO; by = {c["slug"]:c for c in CS.CASES}; sl = bt = ""
    for n,(s,lb) in enumerate(Q["s"]):
        c = by[s]; hid = "" if n==0 else ' tabindex="-1" aria-hidden="true"'
        sl += f'<a class="hr-s{" on" if n==0 else ""}{" dk" if c["th"]["dark"] else ""}" style="{KTH(c)}" href="{u(i,"projects/"+s)}" data-cta="hero-case"{hid} aria-label="{Q["see"][i]}: {c["n"]}">{bigshot(i,c,n==0,n>0,True)}<span class="bs-t">{CS.KIND["site"][i]}</span></a>'
        bt += f'<button type="button" aria-label="{c["n"]}, {lb[i]}" aria-pressed="{str(n==0).lower()}"><b>{c["n"].replace(" Studio Pilates","").replace("Creche ","")}</b><span>{lb[i]}</span></button>'
    return f'<section class="hr" data-th="l" data-n="{len(Q["s"])}"><div class="hr-t"><h1>{H["h1"][i]}</h1><p class="lead">{H["lead"][i]}</p><div class="acts">{cta(i,"hero")}<a class="lnk" href="#solucoes">{Q["sol"][i]} <i aria-hidden="true">↓</i></a></div></div><div class="hr-v" role="group" aria-label="{Q["g"][i]}"><div class="hr-f">{sl}</div><div class="hr-c">{bt}</div><div class="hr-n"><button type="button" class="hr-a" data-go="-1" aria-label="{Q["prev"][i]}"><i aria-hidden="true">←</i></button><button type="button" class="hr-a" data-go="1" aria-label="{Q["next"][i]}"><i aria-hidden="true">→</i></button><button type="button" class="hr-p" aria-label="{Q["pause"][i]}" data-a="{Q["pause"][i]}" data-b="{Q["play"][i]}"><i aria-hidden="true"></i></button></div></div></section>'
def fronts(i):
    Q = X.NEED; r = ""
    for k,p,l in Q["i"]:
        r += f'<li class="nd rv"><h3>{FRONT[k][0][i]}</h3><p>{p[i]}</p><ul>' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}">{(n or SVC[s]["n"])[i]} {ARR}</a></li>' for s,n in l) + '</ul></li>'
    return f'<section class="sec" id="solucoes" data-th="l" aria-labelledby="nd-h"><div class="wrap"><h2 id="nd-h" class="ln ndh">{Q["h"][i]}</h2><p class="lead rv">{Q["l"][i]}</p><ul class="nds">{r}</ul></div></section>'
def works(i):
    H = X.HOME
    return f'<section class="sec" id="projetos" data-th="l" aria-labelledby="proj-h"><div class="wrap"><div class="head pj-h"><h2 id="proj-h" class="ln">{H["ph"][i]}</h2><a class="lnk" href="{u(i,"projects")}">{H["pa"][i]} {ARR}</a></div>{pgrid(i,CS.CASES[:HOME_N])}</div></section>'
def process(i):
    H = X.HOME; Q = X.PROC
    li = "".join(f'<li class="rv" style="--d:{n*.07:.2f}s"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for n,(a,b) in enumerate(Q["s"]))
    dt = "".join(f"<li><b>{a[i]}</b><span>{b[i]}</span></li>" for a,b in STEPS)
    return f'<section class="sec g900" id="metodo" data-th="d" aria-labelledby="mtd-h"><div class="wrap"><div class="head"><h2 id="mtd-h" class="ln">{H["mh"][i]}</h2><p class="lead rv">{H["ml"][i]}</p></div><ol class="pc">{li}</ol><details class="pcd"><summary>{Q["d"][i]}</summary><ol>{dt}</ol></details><a class="lnk" href="{u(i,"about")}#seguranca">{X.A["shl"][i]} {ARR}</a></div></section>'
def ext(href): return ' target="_blank" rel="noopener"' if href.startswith("http") else ""
def pages_(i, c):
    """Páginas internas do site, com legenda. Só aparece nos cases que têm "pages"."""
    if not c.get("pages"): return ""
    li = "".join(f'<li class="cb rv" style="--d:{n%2*.1:.1f}s">{mock(i,k,k,c["n"]+": "+h[i],None,False,"39.5vw")}<h3>{h[i]}</h3><p>{p[i]}</p></li>' for n,(k,h,p) in enumerate(c["pages"]))
    return f'''<section class="sec g100" id="paginas" data-th="l" aria-labelledby="pg-h"><div class="wrap"><div class="head"><h2 id="pg-h" class="ln">{CU["pg_h"][i]}</h2><p class="lead rv">{CU["pg_l"][i]}</p></div><ul class="cbl">{li}</ul></div></section>'''
VID_V = "v1"  # suba ao trocar um vídeo: o navegador guarda o arquivo por 30 dias
KTH = lambda c: f'--kb:{c["th"]["bg"]};--ki:{c["th"]["ink"]};--ka:{c["th"]["ac"]}{c["th"].get("fit","")}'  # fit: enquadramento da tela grande (--bl, --bw, --bm), para não cortar um rosto
def vids(i, v, alt, mob=True):
    f = lambda k,w,h,a: f'<div class="k{k}"><video muted loop playsinline preload="none" width="{w}" height="{h}" poster="/assets/cases/{v}-{k}-{VID_V}.webp" data-src="/assets/cases/{v}-{k}-{VID_V}.mp4"{a}></video></div>'
    return f'<div class="kv" data-vids>{f("d",1280,800,f' aria-label="{e(alt)}"')}{f("m",390,844,' aria-hidden="true"') if mob else ""}<button type="button" class="kb" data-a="{CU["pause"][i]}" data-b="{CU["play"][i]}" aria-label="{CU["play"][i]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M8 5.500v13l11-6.500z"/><path class="pa" d="M7.500 5.500h3v13h-3zM13.500 5.500h3v13h-3z"/></svg></button></div>'
def moves(i, c):
    r = "".join(f'''<li class="mv rv"><div class="mv-m">{vids(i,m["v"],m["h"][i])}</div><div class="mv-t"><h3>{m["h"][i]}</h3><dl><div><dt>{CU["need"][i]}</dt><dd>{m["n"][i]}</dd></div><div><dt>{CU["sol"][i]}</dt><dd>{m["s"][i]}</dd></div></dl></div></li>''' for m in c["moves"])
    return f'''<section class="sec" data-th="l" aria-labelledby="mv-h" style="{KTH(c)}"><div class="wrap"><div class="head"><h2 id="mv-h" class="ln">{CU["mv_h"][i]}</h2><p class="lead rv">{CU["mv_l"][i]}</p></div><ul class="mvs">{r}</ul></div></section>'''
def live(i, c):
    L = CS.LIVE[c["live"]]; c = {**c,"th":c.get("live_th",c["th"])}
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
def typo(i, c):
    Y = c["typo"]; F = [k for k,*_ in Y["f"]]+([Y["it"]] if Y["it"] else [])
    st = "<style>" + "".join(f'@font-face{{font-family:"{k}";src:url(/assets/cases/tipos/{k}.woff2) format("woff2");font-weight:200 900;font-display:swap}}' for k in F) + "</style>"
    fs = "".join(f'<li><span class="ka" aria-hidden="true" style="font-family:{k};font-weight:{w}">Aa</span><div><small>{CU["tt" if n==0 else "ts"][i]}</small><b>{nm}</b><p aria-hidden="true" style="font-family:{k};font-weight:{w}">ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789</p></div></li>' for n,(k,nm,w,_) in enumerate(Y["f"]))
    return f'<div class="ktyp">{st}<div class="kt-s rv" style="--it:{Y["it"] or F[0]}"><h3>{CU["typ"][i]}</h3><p style="font-family:{F[0]};font-weight:{Y["f"][0][2]}">{Y["s"][i]}</p></div><div class="kt-f"><p class="rv">{Y["p"][i]}</p><ul>{fs}</ul></div></div>'
def stage(i, c):
    """Palco do protótipo: a mesma margem do título, com a cor da empresa."""
    N = c["prox"]; return f'<div class="stg{" solo" if N.get("solo") else ""} rv" style="{KTH(c)}">{mock(i,N["img"],N["img"],c["n"]+": "+N["h"][i]+" ("+CU["nx_t"][i].lower()+")",N["url"],False,"70vw",U["explore"][i],CU["nx_o"][i]+": "+N["h"][i]).replace("(max-width:820px) 21vw","(max-width:820px) 270px" if N.get("solo") else "(max-width:820px) 21vw")}</div>'
def nextstep(i, c):
    """Próxima solução: uma só por empresa, sempre rotulada como conceito demonstrativo."""
    N = c["prox"]; opn = f'<a class="btn" href="{N["url"]}">{CU["nx_o"][i]}</a>'
    return f'''<section class="sec nxt" id="proximo" data-th="d" aria-labelledby="nx-h"><div class="wrap"><div class="head"><h2 id="nx-h" class="ln">{CU["nx_h"][i]}</h2><p class="lead rv">{N["p"][i]}</p></div><div class="nx-r"><div><h3>{N["h"][i]}</h3><span class="tag dm">{N["k"][i]}</span><span class="tag dm">{CU["nx_t"][i]}</span></div>{opn}</div>{stage(i,c)}<div class="nx-c"><div><h4>{CU["nx_w"][i]}</h4><p>{N["w"][i]}</p></div><div><h4>{CU["nx_d"][i]}</h4><ul class="ticks">{"".join(f"<li>{x}</li>" for x in N["f"][i])}</ul></div><div><h4>{CU["nx_t"][i]}</h4><p>{CU["nx_n"][i]}</p><a class="lnk" data-svc="{N["s"]}" href="{u(i,N["s"])}">{CU["nx_b"][i]} {ARR}</a></div></div></div></section>'''
def concepts(i, slugs):
    """Nas páginas de serviço: o mesmo protótipo, como exemplo do que a solução pode ser em uma empresa de verdade."""
    by = {c["slug"]:c for c in CS.CASES}; L = [by[s] for s in slugs]
    li = "".join(f'''<li class="cpt"><div class="nx-r"><div><h3>{c["prox"]["h"][i]}</h3><span class="tag lt dm">{c["n"]}</span><span class="tag lt dm">{CU["nx_t"][i]}</span></div><a class="btn" href="{c["prox"]["url"]}">{CU["nx_o"][i]}<span class="vh">: {c["prox"]["h"][i]}</span></a></div>{stage(i,c)}<div class="cp-b"><p>{c["prox"]["w"][i]}</p><div><p class="small">{CU["nx_n"][i]}</p><a class="lnk" href="{u(i,"projects/"+c["slug"])}">{CU["cx_c"][i]}: {c["n"]} {ARR}</a></div></div></li>''' for c in L)
    return f'<section class="sec g100 cpts" id="exemplo" data-th="l" aria-labelledby="cx-h"><div class="wrap"><div class="head"><h2 id="cx-h" class="ln">{CU["cx_h"][i]}</h2><p class="lead rv">{CU["cx_l"][i]}</p></div><ul class="n{len(L)}">{li}</ul></div></section>'
def case_page2(i, c, hm):
    slug = "projects/"+c["slug"]; tr = [hm,(U["proj"][i],"projects"),(c["n"],None)]; dk = c["th"]["dark"]; D = c["dna"]; st_ = KTH(c)
    site = c.get("site",""); go = f'<div class="acts"><a class="lnk" href="{site}"{ext(site)}>{CU["visit"][i]} {ARR}<span class="vh"> {CU["nt"][i]}</span></a></div>' if site and LIVE else ""
    film = f'''<section class="kf{" kdk" if dk else ""}" data-th="{"d" if dk else "l"}" style="{st_}"><div class="wrap"><div class="stg stf">{vids(i,c["film"],c["film_a"][i])}</div><p class="cap">{CU["film_c"][i]}</p></div></section>''' if c.get("film") else f'<section class="csh" data-th="l" style="{st_}"><div class="hr-s on">{bigshot(i,c,True)}</div></section>'
    fx = c.get("facts") or c["story"]
    ctx = f'''<section class="sec ktx" data-th="l"><div class="wrap"><h2 class="vh">{CU["ctx"][i]}</h2><dl class="tri kfx{" c2" if len(fx)==2 else ""}">{"".join(f"<div class=rv style=--d:{n*.1:.1f}s><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for n,(a,b) in enumerate(fx))}</dl></div></section>'''
    sw = "".join(f'<li style="--s:{x}"><i aria-hidden="true"></i><b>{n[i]}</b><span>{x.upper()}</span></li>' for x,n in D["pal"])
    dna = f'''<section class="sec g50 kdn" data-th="l" aria-labelledby="dna-h" style="{st_}"><div class="wrap kdna"><div><h2 id="dna-h" class="ln">{CU["dna_h"][i]}</h2>{"".join(f'<p class="lead rv">{p[i]}</p>' for p in D["p"])}</div><div class="rv">{mock(i,D["img"][0],D["img"][1],D["a"][i],None,False,"46vw")}</div><h3 class="vh">{CU["pal"][i]}</h3><ul class="kpal rv" aria-label="{CU["pal"][i]}">{sw}</ul></div><div class="wrap">{typo(i,c)}</div></section>'''
    mp = "".join(f'<li class="rv" style="--d:{n*.08:.2f}s"><b>{a[i]}</b><ul>{"".join(f"<li>{x[i]}</li>" for x in l)}</ul></li>' for n,(a,l) in enumerate(c["map"]))
    st = f'''<section class="sec g100" data-th="l" aria-labelledby="map-h"><div class="wrap"><div class="head"><h2 id="map-h" class="ln">{CU["map_h"][i]}</h2><p class="lead rv">{c["map_l"][i]}</p></div><ul class="kmap">{mp}</ul><h3 class="ktc">{CU["tech_h"][i]}</h3><ul class="ktec">{"".join(f'<li class="rv"><h4>{a[i]}</h4><p>{b[i]}</p></li>' for a,b in c["tech"])}</ul></div></section>'''
    dec = f'''<section class="sec" data-th="l" aria-labelledby="dec-h" style="{st_}"><div class="wrap"><div class="head"><h2 id="dec-h" class="ln">{CU["dec_h"][i]}</h2><p class="lead rv">{CU["dec_l"][i]}</p></div><ol class="kdec">{"".join(f'<li class="rv" style="--d:{n%2*.1:.1f}s"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for n,(a,b) in enumerate(c["dec"]))}</ol></div></section>''' if c.get("dec") else ""
    pr = f'''<section class="sec" data-th="l" aria-labelledby="pr-h"><div class="wrap"><h2 id="pr-h" class="ln">{CU["proc_h"][i]}</h2>{tri(c["proc"],i)}</div></section>''' if c.get("proc") else ""
    bat = f'<section class="sec" data-th="l" aria-labelledby="ba-h"><div class="wrap"><h2 id="ba-h" class="ln">{c["ba_h"][i]}</h2><ul class="bat">' + "".join(f'<li class="rv"><p><small>{c["ba_k"][0][i]}</small>{a[i]}</p><p><small>{c["ba_k"][1][i]}</small>{b[i]}</p></li>' for a,b in c["ba"]) + "</ul></div></section>" if c.get("ba") else ""
    adr = f'<a href="{site}"{ext(site)}>{site.split("//")[1]}<span class="vh"> {CU["nt"][i]}</span></a>' if site else CU["adv"][i]
    fe = f'''<section class="sec g50" data-th="l" aria-labelledby="dl-h"><div class="wrap"><div class="kfe"><div><h2 id="dl-h" class="ln">{CU["fe_h" if site else "fc_h"][i]}</h2><p class="kad"><small>{CU["adr"][i]}</small>{adr}</p></div><ul class="ticks k2">{"".join(f"<li>{x}</li>" for x in (c.get("feito") or c["deli"])[i])}</ul></div></div></section>'''
    yo = f'''<section class="sec" data-th="l" aria-labelledby="yo-h"><div class="wrap kyo"><h2 id="yo-h" class="ln">{CU["you_h"][i]}</h2><ul>{"".join(f'<li><a data-svc="{s}" href="{u(i,s)}"><b>{t[i]}</b><span>{info(s)["n"][i]}</span>{ARR}</a></li>' for s,t in c["you"])}</ul></div></section>''' if c.get("you") else ""
    pgs = pages_(i,c).replace("sec g100","sec") if c.get("pages") else ""
    body = ph(i,tr,c["n"],c["lead"][i],"g100 kph",f'<div class="cc-k">{kinds(i,c)}</div>{go}') + film + ctx + dna + moves(i,c) + (live(i,c) if c.get("live") else "") + pgs + st + dec + bat + pr + fe + nextstep(i,c) + yo + cnext(i,c)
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
# ------------------------------------------------------------------ área comercial (dados em offers.py)
def _n(v): return f"{v:,}".replace(",",".")
def money(b, k=0): return ("R$\u00a0"+_n(b[0])) if k==0 else (_n(b[1])+"\u00a0€")
def mspan(b, pre="", suf="", tag="b"): return f'<{tag} data-br="{pre}{money(b)}{suf}" data-pt="{pre}{money(b,1)}{suf}">{pre}{money(b)}{suf}</{tag}>'
def mkt(i): return f'<div class="mkt" role="group" aria-label="{X.SOL["mk"][i]}"><button type="button" data-m="br" aria-pressed="true">{X.SOL["br"][i]}</button><button type="button" data-m="pt" aria-pressed="false">{X.SOL["pt"][i]}</button></div>'
def pbase(o):
    P = {p["id"]:p for p in o["plans"]+o.get("fmts",[])}
    return [{**P.get(b["id"],{}),**b} for b in o["bases"]]
def ytx(i, y):
    """{980|178} vira R$ 980 ou 178 €, conforme o país escolhido."""
    return re.sub(r"\{([\d.]+)\|([\d.]+)\}",lambda m:f'<span class="nwr" data-br="R$\u00a0{m[1]}" data-pt="{m[2]}\u00a0€">R$\u00a0{m[1]}</span>',y[i])
def gain(x):
    a,_,b = x.partition("|"); return f"<li><b>{a}</b>{' '+b if b else ''}</li>"
def pg_offer(s): return PR.PG.get(s) or OX.OF[s]
def pg_ext(i, s): return (PR.INFO[s]["ext"] if s in PR.INFO else X.EXT[s])[i]
def info(s):
    """Dados de página: as três ofertas de presença vêm de presence.py; as demais, de SVC."""
    return {**SVC.get(s,{}),**PR.INFO.get(s,{})}
PAGES3 = list(PR.INFO); SVCP = PAGES3+[s for s in SVC if s not in PR.INFO]
def calc2(i, s, o, pr, ds, ext):
    """Calculadora das páginas de Soluções: mesma lógica da Home, grade alinhada e resumo com a linha do projeto."""
    W = OX.UI; Q = PR.TX; mo = W["mo"][i]; np = o.get("noprice")
    tag = lambda b: (W["bals"] if b.get("bal") else b.get("tag") or T("Para fazer mais","To do more","Para hacer más"))[i]
    bs = "".join(f'<label class="bs"><input type="radio" name="cb-{s}" value="{b["id"]}"{" checked" if b["id"]==o["start"] else ""}><span><i>{tag(b)}</i><b>{strip(b["n"][i])}</b><span class="bd">{ds(b)}</span>{pr(b)}</span></label>' for b in pbase(o))
    al = sorted([a for _,l in o["groups"] for a in l],key=lambda a: 0 if a.get("top") else 1); hastop = any(a.get("top") for a in al)
    def row(a):
        ev = not a.get("b") and not a.get("m"); p = f'<span class="ad-p ev">{(Q["prop"] if np else W["evl"])[i]}</span>' if ev else f'<span class="ad-p">{mspan(a["b"],"+ ",tag="span") if a.get("b") else mspan(a["m"],"+ ",mo,"span")}</span>'
        tx = f'<span class="ad-t"><b>{a["n"][i]}</b><small>{a["d"][i]}</small></span>{p}'; xt = ' data-x' if hastop and not a.get("top") else ""
        if a.get("max"): return f'<li class="ad qty" data-a="{a["id"]}"{xt}>{tx}<span class="stp"><button type="button" data-q="-1" aria-label="{W["less"][i]}: {a["n"][i]}">−</button><output aria-label="{a["n"][i]}">0</output><button type="button" data-q="1" aria-label="{W["more"][i]}: {a["n"][i]}">+</button></span></li>'
        return f'<li class="ad" data-a="{a["id"]}"{xt}><label>{tx}<input type="checkbox" value="{a["id"]}"><i aria-hidden="true"></i></label></li>'
    web = s=="website-design"
    hint = f'<div class="c-h" hidden><p>{W["hint"][i]}</p><button type="button" class="tb">{W["hintb"][i]}</button></div>' if web else ""
    fp = f'<p class="small c-fp" hidden>{W["from_pro"][i]}</p>' if web else ""
    allb = f'<button type="button" class="tb c-all">{W["all6"][i]}</button>' if hastop else ""
    tot = f'<p class="c-l">{Q["inv"][i]}</p><p class="c-v0">{Q["prop"][i]}</p><p class="c-q">{Q["propx"][i]}</p>' if np else f'<p class="c-l">{W["est"][i]}</p><p class="c-v" aria-live="polite"></p><p class="c-q" hidden>{Q["propx"][i]}</p><p class="c-m" hidden></p><p class="c-pay" data-br="{Q["pay"][i]}" data-pt="{Q["payp"][i]}">{Q["pay"][i]}</p><label class="c-t"><input type="checkbox"><i aria-hidden="true"></i><span>{W["mtog"][i]}</span></label>'
    return f'<form class="cg" data-s="{s}" novalidate><div class="c-in"><fieldset><legend>{W["s1"][i]}</legend>{"" if np else mkt(i)}<div class="bss n{len(o["bases"])}">{bs}</div></fieldset><fieldset><legend>{W["s2"][i]}</legend><ul class="ads">{"".join(row(a) for a in al)}</ul>{allb}{fp}</fieldset></div><aside id="monte-resumo" class="c-s" tabindex="-1" aria-label="{W["sum"][i]}"><h3>{W["sum"][i]}</h3><div class="c-d lin" aria-hidden="true"></div><ul class="c-i"></ul>{tot}{hint}<a class="btn c-go" data-cta="calc" href="{u(i,"contact")}?s={s}&amp;q=1">{W["go"][i]}</a><p class="c-dis">{(X.SOL["prop"] if np else W["dis"])[i]}</p><p class="c-x"><b>{(X.SOL["ext"] if np else W["third"])[i]}:</b> {ext}.</p><button type="button" class="tb c-r">{W["rst"][i]}</button></aside></form>'
def cform(i, s, wiz=False, pg=False):
    """Calculadora de uma solução. wiz=True: em etapas, na Home."""
    o = OX.OF[s] if wiz and not pg else pg_offer(s); W = OX.UI; mo = W["mo"][i]; np = o.get("noprice"); ext = X.EXT[s][i] if wiz and not pg else pg_ext(i,s)
    quote = lambda b: not b.get("b") and not b.get("m")
    pr = lambda b: ("" if wiz else f'<small>{PR.TX["prop"][i]}</small>') if np or quote(b) else f'<small>{mspan(b["b"],tag="span") if b.get("b") else mspan(b["m"],suf=mo,tag="span")}</small>'
    ds = lambda b: (b.get("w") or b.get("q") or b.get("d") or b.get("p"))[i]
    if not wiz: return calc2(i,s,o,pr,ds,ext)
    bs = "".join(f'<label class="bs"><input type="radio" name="cb-{s}" value="{b["id"]}"{" checked" if b["id"]==o["start"] else ""}><span><b>{strip(b["n"][i])}{"<em>"+W["bals"][i]+"</em>" if b.get("bal") else ""}</b><span class="bd">{ds(b)}</span>{pr(b)}</span></label>' for b in pbase(o))
    hastop = any(a.get("top") for _,l in o["groups"] for a in l)
    def row(a):
        ev = not a.get("b") and not a.get("m"); p = f'<span class="ad-p ev">{W["evl"][i]}</span>' if ev and not np else "" if np else f'<span class="ad-p">{mspan(a["b"],"+ ",tag="span") if a.get("b") else mspan(a["m"],"+ ",mo,"span")}</span>'
        tx = f'<span class="ad-t"><b>{a["n"][i]}</b><small>{a["d"][i]}</small></span>{p}'; xt = ' data-x' if hastop and not a.get("top") else ""
        if a.get("max"): return f'<li class="ad qty" data-a="{a["id"]}"{xt}>{tx}<span class="stp"><button type="button" data-q="-1" aria-label="{W["less"][i]}: {a["n"][i]}">−</button><output aria-label="{a["n"][i]}">0</output><button type="button" data-q="1" aria-label="{W["more"][i]}: {a["n"][i]}">+</button></span></li>'
        return f'<li class="ad" data-a="{a["id"]}"{xt}><label>{tx}<input type="checkbox" value="{a["id"]}"><i aria-hidden="true"></i></label></li>'
    al = [a for _,l in o["groups"] for a in l]
    al = sorted(al,key=lambda a: 0 if a.get("top") else 1)
    gs = f'<ul class="ads">{"".join(row(a) for a in al)}</ul>' + (f'<button type="button" class="tb c-all">{W["all6"][i]}</button>' if hastop else "")
    web = s=="website-design"
    hint = f'<div class="c-h" hidden><p>{W["hint"][i]}</p><button type="button" class="tb">{W["hintb"][i]}</button></div>' if web else ""
    fp = f'<p class="small c-fp" hidden>{W["from_pro"][i]}</p>' if web else ""
    tot = "" if np else f'<p class="c-l">{W["est"][i]}</p><p class="c-v" aria-live="polite"></p><p class="c-m" hidden></p><label class="c-t"><input type="checkbox"><i aria-hidden="true"></i><span>{W["mtog"][i]}</span></label>'
    lg = lambda n,k: f'<legend{" tabindex=-1" if wiz else ""}>{W[k][i]}</legend>'
    det = f'<a class="lnk" href="{u(i,s)}">{W["more1"][i]} {ARR}</a>' if wiz else ""
    return f'<form class="cg{" wzf" if wiz else ""}" data-s="{s}" novalidate{" hidden" if wiz else ""}><div class="c-in"><fieldset data-st="2">{lg(2,"s1")}{"" if np else mkt(i)}<div class="bss n{len(o["bases"])}">{bs}</div></fieldset><fieldset data-st="3">{lg(3,"s2")}{gs}{fp}</fieldset></div><aside class="c-s" data-st="4" tabindex="-1" aria-label="{W["sum"][i]}"><div class="c-1"><div class="c-d" aria-hidden="true"></div><h3>{W["sum"][i]}</h3><ul class="c-i"></ul></div><div class="c-2">{tot}{"".join(f"""<div class="c-y" data-b="{b["id"]}" hidden>""" + (f"""<p>{ytx(i,b["y"])}</p>""" if b.get("y") else "") + (f"""<ul>{"".join(f"<li>{x.split(chr(124))[0]}</li>" for x in b["k"][i])}</ul>""" if b.get("k") else "") + "</div>" for b in pbase(o))}{hint}<a class="btn c-go" data-cta="calc" href="{u(i,"contact")}?s={s}&amp;q=1">{W["go"][i]}</a><p class="c-dis">{(X.SOL["prop"] if np else W["dis"])[i]}</p><p class="c-x"><b>{(X.SOL["ext"] if np else W["third"])[i]}:</b> {ext}.</p><button type="button" class="tb c-r">{W["rst"][i]}</button>{det}</div></aside></form>'
def wizard(i, crumb=""):
    """Home e "Quanto custa" usam as mesmas ofertas das páginas de Soluções (sincronizado em 30/12, com aprovação da Dandara)."""
    W = OX.UI; pg = True; GO = {**PR.GOAL2,**{k:v for k,v in OX.GOAL.items() if k not in PR.GOAL2}} if pg else OX.GOAL
    rows = "".join(f'<li><a href="{u(i,s)}#monte" data-go="{s}"><b>{g[i]}</b><span>{(info(s) if pg else SVC[s])["n"][i]}</span>{ARR}</a></li>' for s,g in GO.items())
    st = "".join(f'<li><span>{x[i]}</span></li>' for x in W["w"])
    return f'<section class="sec gk wz" id="monte" data-th="d" aria-labelledby="wz-h"><div class="wrap">{crumb}<div class="head"><{"h1" if crumb else "h2"} id="wz-h" class="ln">{W["wh"][i]}</{"h1" if crumb else "h2"}><p class="lead rv">{W["wl"][i]}</p></div><ol class="wz-p" aria-hidden="true">{st}</ol><p class="vh wz-l" aria-live="polite" data-l="{W["stp"][i]}"></p><div class="wz-m"><div class="wz-s"><div class="wz-b1" data-st="1"><{"h2" if crumb else "h3"} class="wq" tabindex="-1">{W["w1"][i]}</{"h2" if crumb else "h3"}><ul class="wz-g">{rows}<li class="un"><a href="{u(i,"contact")}?s=unsure" data-cta="calc-unsure"><b>{W["unsure"][i]}</b>{ARR}</a></li></ul></div>{"".join(cform(i,s,True,pg) for s in GO)}<div class="wz-n" hidden><button type="button" class="tb" data-w="-1">{W["back"][i]}</button><span class="wz-t" aria-hidden="true"></span><button type="button" class="btn sm" data-w="1" data-l="{W["next"][i]}" data-f="{W["fin"][i]}">{W["next"][i]}</button></div></div><aside class="wz-v" aria-hidden="true"><p class="vz">{X.CALC["v0"][i]}</p><ol class="vn"></ol><p class="vt"><small>{W["est"][i]}</small><b></b></p></aside></div></div></section>'
def why(i):
    Z = X.WHY
    return f'<section class="sec g50" id="por-que" data-th="l" aria-labelledby="why-h"><div class="wrap"><div class="head"><h2 id="why-h" class="ln">{Z["h"][i]}</h2><p class="lead rv">{Z["l"][i]}</p></div><ul class="whyl">{"".join(f"""<li class="rv" style="--d:{n*.07:.2f}s"><h3>{a[i]}</h3><p>{b[i]}</p></li>""" for n,(a,b) in enumerate(Z["i"]))}</ul><a class="lnk" style="margin-top:30px" href="{u(i,"about")}">{Z["a"][i]} {ARR}</a></div></section>'
# explicações: a primeira vez que um termo aparece em cada seção, fora de links, botões e títulos
NOG = {"a","button","label","summary","h1","h2","h3","h4","select","option","script","style","svg","noscript","legend","nav"}
def gloss(i, h):
    G = [(k,re.compile(r"(?<![\w-])("+p[i]+r")(?![\w-])")) for k,(p,_) in OX.GLOSS.items()]
    out = []; st = []; seen = set(); skip = False
    for x in re.split(r"(<[^>]+>)",h):
        if x.startswith("<"):
            m = re.match(r"<(/?)([a-z0-9]+)",x)
            if m:
                if m[2]=="section" and not m[1]: seen = set(); skip = "sdemo" in x or 'id="demo"' in x or "ph gk" in x
                if m[2] in NOG and not x.endswith("/>"):
                    if m[1]: st and st.pop()
                    else: st.append(m[2])
        elif x.strip() and not st and not skip:
            for k,rx in G:
                if k in seen: continue
                n = rx.sub(lambda m: f"\x01{k}\x02{m[1]}\x03",x,count=1)
                if n!=x and "\x01" not in x[:rx.search(x).start()].rsplit("\x03",1)[-1]: x = n; seen.add(k)
        out.append(x)
    return re.sub("\x01(\\w+)\x02([^\x03]+)\x03",r'<button type="button" class="tm" data-g="\1" aria-expanded="false">\2</button>',"".join(out))
def gtx(i): return {k:v[i] for k,(_,v) in OX.GLOSS.items()}
def strategy(i):
    Z = PR.STRAT
    li = "".join(f'<li class="rv" style="--d:{n*.07:.2f}s"><p class="sq">{q[i]}</p><p class="sa"><small>{Z["b"][i]}</small>{r[i]}</p><p class="sk">{k[i]}</p></li>' for n,(q,r,k) in enumerate(Z["q"]))
    return f'<section class="sec gk" id="estrategia" data-th="d" aria-labelledby="str-h"><div class="wrap"><div class="str"><h2 id="str-h" class="ln">{Z["h"][i]}</h2><p class="lead rv">{Z["l"][i]}</p></div><ol class="strl">{li}</ol><p class="small stn">{Z["n"][i]}</p></div></section>'
def custom(i, s=""):
    Z = PR.CUST
    return f'<aside class="cust rv" aria-labelledby="cu-h"><div><h3 id="cu-h">{Z["h"][i]}</h3><p>{Z["l"][i]}</p></div><div><ul>{"".join(f"<li>{x}</li>" for x in Z["i"][i])}</ul><a class="btn" data-cta="custom" href="{u(i,"contact")}{"?s="+s if s else "?s=unsure"}">{Z["b"][i]}</a></div></aside>'
def beyond(i, s):
    """Em toda página de serviço: a porta para o que não cabe nas opções."""
    Z = PR.CUST; B = PR.BEY[s]
    return f'<section class="sec gk byd" id="personalizado" data-th="d" aria-labelledby="by-h"><div class="wrap byd-g"><div><h2 id="by-h" class="ln">{Z["h"][i]}</h2><p class="lead rv">{B[0][i]}</p><div class="acts rv"><a class="btn" data-cta="custom" href="{u(i,"contact")}?s={s}">{Z["b"][i]}</a></div></div><ul class="byl">{"".join(f'<li class="rv" style="--d:{n*.07:.2f}s"><span>{x}</span></li>' for n,x in enumerate(B[1][i]))}</ul></div></section>'
def payment(i, bg=""):
    Z = PR.PAY; x = Z["pix"]; c = Z["card"]
    return f'<section class="sec {bg}" id="pagamento" data-th="l" aria-labelledby="py-h"><div class="wrap"><div class="head"><h2 id="py-h" class="ln">{Z["h"][i]}</h2><p class="lead rv">{Z["l"][i]}</p></div><div class="payb rv"><div><small>{Z["tag"][i]}</small><p class="pn">{x[0][i]}</p><p>{x[1][i]}</p></div><div><small>{Z["tag"][i]}</small><p class="pn">{c[0][i]}</p><p>{c[1][i]}</p></div></div><div class="payn"><p>{Z["n"][i]}</p><p>{Z["pt"][i]} <a href="{u(i,"payments")}">{Z["a"][i]}</a></p></div></div></section>'
def paystrip(i):
    """Faixa compacta da Home: o que cada mercado usa para pagar."""
    Z = PR.PAYH
    col = "".join(f'<div><h3>{a[i]} <span>{b[i]}</span></h3><ul>{"".join(f"<li><b>{x[i]}</b><span>{y[i]}</span></li>" for x,y in l)}</ul></div>' for a,b,l in Z["m"])
    return f'<section class="sec pys" id="pagamento" data-th="l" aria-labelledby="ps-h"><div class="wrap"><div class="pys-g rv"><div><h2 id="ps-h">{Z["h"][i]}</h2><p>{Z["l"][i]}</p></div>{col}</div><p class="small">{Z["n"][i]} <a href="{u(i,"payments")}">{PR.PAY["a"][i]}</a></p></div></section>'
def switch3(i, s):
    return f'<nav class="sw3" aria-label="{PR.TX["sw"][i]}">' + "".join(f'<a href="{u(i,k)}"{" aria-current=page" if k==s else ""}><b>{v["n"][i]}</b><span>{v["s"][i]}</span></a>' for k,v in PR.INFO.items()) + "</nav>"
def bundles(i):
    """Pacotes integrados: soma dos preços publicados, preço do pacote e economia, sempre calculados."""
    Z = PR.DL.BD; out = ""
    for b in Z["p"]:
        rows = [(n[i],PR.price(*k)) for n,k in b["i"]]; tb,te = (sum(v[x] for _,v in rows) for x in (0,1)); pr = b["price"]; sv = (tb-pr[0],te-pr[1]); pc = [f"{a/t*100:.1f}%" if i==1 else f"{a/t*100:.1f}%".replace(".",",") for a,t in zip(sv,(tb,te))]; sx = [f'{Z["sav"][i]} {money(sv,k)} ({pc[k]})' for k in (0,1)]
        out += f'<article class="bdl" id="{b["id"]}"><div><h3>{b["n"][i]}</h3><p class="bw">{b["w"][i]}</p><ol>{"".join(f"<li>{x}</li>" for x in b["f"][i])}</ol></div><div><table><caption>{Z["sep"][i]}</caption><tbody>{"".join(f"<tr><th scope=row>{n}</th><td>{mspan(v,tag=chr(115)+chr(112)+chr(97)+chr(110))}</td></tr>" for n,v in rows)}</tbody><tfoot><tr><th scope="row">{Z["tot"][i]}</th><td>{mspan((tb,te),tag="span")}</td></tr></tfoot></table><p class="ppr"><small>{Z["one"][i]}</small>{mspan(pr)}</p><p class="bs-v"><span data-br="{sx[0]}" data-pt="{sx[1]}">{sx[0]}</span></p><a class="btn" data-cta="{b["id"]}" href="{u(i,"contact")}?s={b["id"]}">{Z["ask"][i]}<span class="vh">: {b["n"][i]}</span></a></div></article>'
    S = X.SOL; sm = "".join(f'<li><b>{a[i]}</b><span class="gs">{c[i]}</span><span class="gv" data-br="{X.PACKP[n][0]}" data-pt="{X.PACKP[n][1]}">{X.PACKP[n][0]}</span></li>' for n,(a,c) in enumerate(S["packs"]))
    return f'<section class="sec gk" id="combinacoes" data-th="d" aria-labelledby="pk-h"><div class="wrap"><div class="head"><h2 id="pk-h" class="ln">{Z["h"][i]}</h2><p class="lead rv">{Z["l"][i]}</p></div>{mkt(i)}{out}<p class="small bn">{Z["n"][i]}</p><h3 class="bo-h">{Z["oh"][i]}</h3><ul class="gl bo-l">{sm}</ul></div></section>'
def teaser(i):
    Z = PR.DL.BD; return f'<aside class="cust rv" aria-labelledby="tz-h"><div><h3 id="tz-h">{Z["tz"][i]}</h3><p>{Z["tl"][i]}</p></div><div><a class="btn" data-cta="bundles" href="{u(i,"solutions")}#combinacoes">{Z["tb"][i]}</a></div></aside>'
def offer(i, s):
    o = pg_offer(s); W = OX.UI; Q = PR.TX; mo = W["mo"][i]; np = o.get("noprice")
    def price(p):
        cap = lambda k: f'<small>{W["frm"][i]}, {W[k][i]}</small>'
        if p["b"]: return f'<p class="ppr">{cap("once")}{mspan(p["b"])}</p>'
        if p["m"]: return f'<p class="ppr">{cap("monly")}{mspan(p["m"],suf=mo)}</p>'
        return f'<p class="ppr"><small>{Q["inv"][i]}</small><b>{Q["prop"][i]}</b></p>'
    pick = lambda p, c="btn": f'<a class="{c}" href="#monte" data-pick="{p.get("sel") or p["id"]}"{" data-padd="+p["add"] if p.get("add") else ""}>{W["pick"][i]}<span class="vh">: {strip(p["n"][i])}</span></a>'
    yy = lambda p: PR.WHYQ.get(p["id"]) or p.get("y")
    def allin(p):
        Z = PR.TX; n = o["plans"].index(p); prev = {y for q in o["plans"][:n] for y in q["d"][i]} if p.get("pl") else set(); rest = [y for y in p["d"][i][5:] if y not in prev]
        mn = f'<p><b>{Z["aft"][i]}</b> {W["mopt"][i][0].lower()+W["mopt"][i][1:]}, {mspan(p["m"],suf=mo,tag="span")}.</p>' if p.get("b") and p.get("m") else ""
        return f'<details><summary>{Z["alln"][i]}<span class="vh">: {strip(p["n"][i])}</span></summary>' + (f'<ul>{"".join(gain(x) for x in rest)}</ul>' if rest else "") + f'<p><b>{Z["not"][i]}</b> {p["o"][i]}</p>{mn}{f"""<p>{p["ft"][i]}</p>""" if p.get("ft") else ""}</details>'
    cards = "".join(f'<li class="pl{" hi" if p.get("hi") else ""}"><p class="pl-t">{(W["bal"] if p.get("bal") else p.get("tag",W["bal"]))[i]}</p><h3>{p["n"][i]}</h3><p class="pl-p">{p["p"][i]}</p><p class="pl-w">{p["w"][i]}</p>{price(p)}<p class="pl-y">{ytx(i,yy(p)) if yy(p) else ""}</p><p class="pl-a">{p["pl"][i] if p.get("pl") else X.SOL["incl"][i]+":"}</p><ul>{"".join(gain(x) for x in p["k"][i])}</ul><div class="pl-f">{allin(p)}</div>{pick(p)}</li>' for p in o["plans"])
    nm = lambda p: PR.TIER[o["plans"].index(p)][i] if o.get("cmp") else strip(p["n"][i])
    five = ""; qt = Q["q5" if o.get("cmp") else "q5b"][i]
    if o.get("five"): five = f'<details class="fvd" open><summary><h3>{qt}</h3></summary><div class="fv{" f2" if len(o["plans"])==2 else ""}" role="table" aria-label="{qt}"><div class="fr fh" role="row"><span role="columnheader" class="vh">{T("Pergunta","Question","Pregunta")[i]}</span>{"".join(f"<span role=columnheader>{nm(p)}</span>" for p in o["plans"])}</div>' + "".join(f'<div class="fr" role="row"><b role="rowheader">{q[i]}</b>' + "".join(f'<span role="cell"{" class=mid" if n==1 else ""}><small aria-hidden="true">{nm(o["plans"][n])}</small>{x[i]}</span>' for n,x in enumerate(v)) + "</div>" for q,v in o["five"]) + "</div></details>"
    dep = f'<h3 class="fmh">{o["dep"]["h"][i]}</h3><ul class="tri c3">' + "".join(f'<li><h4>{a[i]}</h4><p>{b[i]}</p></li>' for a,b in o["dep"]["i"]) + "</ul>" if o.get("dep") else ""
    ttl = T("Duas formas de <em>contratar</em>","Two ways to <em>hire</em>","Dos formas de <em>contratar</em>") if len(o["plans"])==2 else Q["three"]
    op = f'<section class="sec ofr" id="opcoes" data-th="l" aria-labelledby="op-h"><div class="wrap"><div class="head"><h2 id="op-h" class="ln">{ttl[i]}</h2><p class="lead rv">{o["l"][i]}</p></div>{"" if np else mkt(i)}<ol class="pls{" two2" if len(o["plans"])==2 else ""}">{cards}</ol>{f"""<p class="small pln">{o["note"][i]}</p>""" if s not in ("website-design","landing-pages") else ""}{five}{dep}{teaser(i) if s in ("website-design","crm-sales-management","ai-agents-automation") else ""}</div></section>'
    bar = "" if np else f'<div class="c-bar" aria-hidden="true"><span></span><a href="#monte-resumo" tabindex="-1">{W["see"][i]}</a></div>'
    b_ = f'<section class="sec g100 calc" id="monte" data-th="l" aria-labelledby="bd-h"><div class="wrap"><div class="head"><h2 id="bd-h" class="ln">{W["b_h"][i]}</h2><p class="lead rv">{W["b_ls" if np else "b_l"][i]}</p></div><noscript><p>{W["js"][i]}</p></noscript>{cform(i,s)}</div>{bar}</section>'
    return op + b_
def groups(i):
    """Valores por categoria, em camadas. Sem preço definido, a linha diz "Sob proposta"; nunca fica vazia."""
    W = OX.UI; mo = W["mo"][i]; out = ""
    for n,s in enumerate(SVCP):
        o = pg_offer(s); v = info(s); L = [p for p in o["plans"]]; pr = [p for p in L if p.get("b")] or [p for p in L if p.get("m")]
        lo = min(pr,key=lambda p:(p.get("b") or p["m"])[0]) if pr else None
        top = f'<span class="gp"><small>{W["frm"][i]}</small> {mspan(lo["b"],tag="span")}</span>' if lo else f'<span class="gp">{PR.TX["prop"][i]}</span>'
        cell = lambda p: mspan(p["b"],tag="span") if p.get("b") else mspan(p["m"],suf=mo,tag="span") if p.get("m") else PR.TX["prop"][i]
        sub = lambda p: W["mopt"][i]+": "+mspan(p["m"],suf=mo,tag="span") if p.get("b") and p.get("m") else (W["nomo"] if p.get("b") else W["monly"] if p.get("m") else PR.WHYQ.get(p["id"]) or PR.YP)[i]
        out += f'<details{" open" if n==0 else ""}><summary><b>{v["n"][i]}</b>{top}</summary><ul class="gl">' + "".join(f'<li><b>{strip(p["n"][i])}</b><span class="gs">{sub(p)}</span><span class="gv">{cell(p)}</span></li>' for p in L) + f'</ul><a class="lnk" href="{u(i,s)}#opcoes">{PR.TX["see"][i]}<span class="vh">: {v["n"][i]}</span> {ARR}</a></details>'
    return f'<div class="grps">{out}</div>'
def calc(i, s, page=False):
    o = pg_offer(s) if page else OX.OF[s]; W = OX.UI
    A = [dict({k:a[k] for k in ("id","b","b2","m","max","on","bb","mx","req") if k in a}, n=a["n"][i], p=a["n"][0], x=int(any(z.get("top") for _,q in o["groups"] for z in q) and not a.get("top"))) for _,l in o["groups"] for a in l]
    return {"s":s,"mo":W["mo"][i],"start":o["start"],"np":o.get("noprice",0),"bases":[{**{k:b.get(k) for k in ("id","b","m","pg","lg","inc")},"n":strip(b["n"][i]),"p":strip(b["n"][0])+(f" ({b['ti']})" if b.get("ti") else "")} for b in pbase(o)],"adds":A,"t":{**{k:W[k][i] for k in ("evl","evn","incl","mopt","mline","prop","once")},**({"plus":PR.TX["plus"][i]} if page else {})}}
def sfaq(s):
    o = pg_offer(s); return ([] if o.get("noprice") else OX.FAQP) + ([OX.FAQM] if o["maint"] in ("site","shop") else []) + o["faq"] + (o.get("faq2",[]) + [q for q in SVC[s]["faq"] if not (o.get("faq2") and q[0][0].startswith("Por que o preço"))] if s in SVC else [])
def ph(i, tr, h1, lead="", cls="", after=""): return f'<section class="ph {cls}" data-th="{"d" if cls in ("gk","g900") else "l"}"><div class="pd" aria-hidden="true"></div><div class="wrap">{crumbs(i,tr)}<h1>{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{after}</div></section>'

for i in range(3):
    H = X.HOME; hm = (U["home"][i],"")
    # ---- início
    body = "\n".join([hero(i),fronts(i),wizard(i),works(i),why(i),process(i),paystrip(i),f'''<section class="sec g100" data-th="l" aria-labelledby="faq-h"><div class="wrap faqg"><h2 id="faq-h" class="ln">{H["fh"][i]}</h2>{faq(H["faq"],i)}<div class="fq-a">{askbox(i)}</div></div></section>'''])
    page(i,"index",H["title"][i],H["desc"][i],body,[faqld(H["faq"],i)],home=True,txt={"calcs":[calc(i,s,True) for s in [*PR.GOAL2,*[k for k in OX.GOAL if k not in PR.GOAL2]]]})
    # ---- quanto custa: a calculadora em página própria
    Q = X.CALC; tr = [hm,(Q["nav"][i],None)]
    fq = OX.FAQP+[OX.FAQM]+[X.HOME["faq"][1],OX.OF["website-design"]["faq"][0]]
    body = f'<div class="calcp">{wizard(i,crumbs(i,tr))}</div>' + f'''<section class="sec" id="custos" data-th="l"><div class="wrap"><h2 class="ln">{X.SOL["ch"][i]}</h2>{cost(i)}{teaser(i)}</div></section><section class="sec g100" data-th="l"><div class="wrap faqg"><h2 class="ln">{Q["qh"][i]}</h2>{faq(fq,i)}<div class="fq-a">{askbox(i)}</div></div></section>'''
    page(i,"calculator",Q["title"][i],Q["desc"][i],body,[bcld(i,tr,"calculator"),faqld(fq,i)],dark=True,txt={"calcs":[calc(i,s,True) for s in [*PR.GOAL2,*[k for k in OX.GOAL if k not in PR.GOAL2]]]})
    # ---- soluções
    S = X.SOL; tr = [hm,(U["sol"][i],None)]; fr = ""
    for n,(k,(nm,q,_)) in enumerate(FRONT.items()):
        its = PAGES3+["seo-geo-local-visibility"] if k=="presence" else [s for s,v in SVC.items() if s!="ai-agents-automation" and v["f"]==k or (k=="sales" and s=="ai-agents-automation")]
        fr += f'<section class="sec {["","g100",""][n]}" id="{k}" data-th="l" style="padding-block:clamp(56px,7vw,104px)"><div class="wrap front"><div><h2 class="ln">{nm[i]}</h2><p class="q">{q[i]}</p></div><ul class="svc">' + "".join(f'<li><a data-svc="{s}" href="{u(i,s)}"><h3>{info(s)["n"][i]}</h3><p>{info(s)["l"][i]}</p>{f"""<small>{info(s)["tec"][i]}</small>""" if s not in PR.INFO else ""}{ARR}</a></li>' for s in its) + "</ul></div></section>"
    body = ph(i,tr,S["h1"][i],S["lead"][i],"g900") + fr + strategy(i) + f'<section class="sec" id="investment" data-th="l" aria-labelledby="in-h"><div class="wrap"><div class="head"><h2 id="in-h" class="ln">{S["ih"][i]}</h2><p class="lead rv">{S["il"][i]}</p></div>{mkt(i)}{groups(i)}<p class="small pln"><a class="lnk" href="{u(i,"calculator")}#custos">{S["allc"][i]} {ARR}</a></p>{custom(i)}</div></section>' + bundles(i) + payment(i,"g100") + sectors(i)
    page(i,"solutions",S["title"][i],S["desc"][i],body,[bcld(i,tr,"solutions"),{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"url":SITE+u(i,s),"name":info(s)["n"][i]} for n,s in enumerate(SVCP)]}],dark=True)
    # ---- páginas de solução
    for s in SVCP:
        v = info(s); o = pg_offer(s); three = s in PR.INFO; rel = v.get("rel") or [k for k in PAGES3 if k!=s]+["seo-geo-local-visibility"]
        tr = [hm,(U["sol"][i],"solutions"),(v["n"][i],None)]; fq = sfaq(s); L = lambda r: info(r)["n"][i]
        intro = f'<section class="sec sin" data-th="l"><div class="wrap">{switch3(i,s) if three else ""}<h2 class="vh">{S["what"][i]}</h2><p class="tec">{v["tec"][i]}</p><p class="def rv">{v["d"][i]}</p><div class="two" style="margin-top:clamp(44px,5vw,80px)"><div class="rv"><h3 style="margin-bottom:16px">{S["when"][i]}</h3><ul class="ticks no">{"".join(f"<li>{x}</li>" for x in v["fit"][i][:3])}</ul></div><div class="rv" style="--d:.1s"><h3 style="margin-bottom:16px">{OX.UI["after"][i]}</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in o["res"][i])}</ul></div></div></div></section>'
        sd = lambda: f'<section class="sec sdemo g100" data-th="l" aria-labelledby="sd-h"><div class="wrap"><h2 id="sd-h" class="ln">{S["see"][i]}</h2>{demo(v.get("demo") or "site",i,False)}</div></section>'
        see,more = {"website-design":(works(i).replace('class="sec"','class="sec g100"',1),""),"landing-pages":(VT.lps(i),""),"crm-sales-management":(VT.crms(i),VT.cop(i)+concepts(i,["creche-rosa-de-saron"])),"ai-agents-automation":(VT.agents(i),VT.flows(i)+concepts(i,["beatriz-galdino"])),"custom-software":(VT.dashes(i),concepts(i,["dr-alvaro-cabral","felicita"]))}.get(s) or (sd(),"")
        body = ph(i,tr,v["h1"][i],"","gk",f'<div class="acts"><a class="btn" href="#opcoes">{PR.TX["see"][i]}</a><a class="lnk" data-cta="service-hero" href="{u(i,"contact")}?s={s}">{U["cta"][i]} {ARR}</a></div>') + intro + see + offer(i,s) + more + beyond(i,s) + f'<section class="sec g50" data-th="l"><div class="wrap faqg"><h2 class="ln">{H["fh"][i]}</h2>{faq(fq,i)}<div class="fq-a">{askbox(i)}<h3 class="rl">{S["rel"][i]}</h3>{"".join(f"""<div><a class="lnk" data-svc="{r}" href="{u(i,r)}">{L(r)} {ARR}</a></div>""" for r in rel)}</div></div></section>'
        pk_ = o.get("price") or (["ess","site","pre"] if s=="website-design" else v.get("price"))
        page(i,s,v["title"][i],v["desc"][i],body,[bcld(i,tr,s),{"@type":"Service","name":v["n"][i],"alternateName":v["tec"][i],"description":v["d"][i],"serviceType":v["n"][i],"url":SITE+u(i,s),"provider":{"@id":SITE+"/#org"},"areaServed":ORG["areaServed"],**({"offers":offers(pk_)} if pk_ else {})},faqld(fq,i)],dark=True,txt={**dtxt(i),"calc":calc(i,s,True)})
    # ---- projetos (página principal de cases) e uma página por case
    Q = X.P; tr = [hm,(U["proj"][i],None)]
    body = ph(i,tr,CU["h1"][i],CU["lead"][i],"gk",f'<p class="small" style="margin-top:14px;max-width:62ch">{CU["note"][i]}</p>') + f'''<section class="sec g100" data-th="l"><div class="wrap">{pgrid(i,CS.CASES,"h2",True)}</div></section>'''
    page(i,"projects",Q["title"][i],Q["desc"][i],body,[bcld(i,tr,"projects"),{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n+1,"url":SITE+u(i,"projects/"+c["slug"]),"name":c["n"]} for n,c in enumerate(CS.CASES)]}])
    for c in CS.CASES: case_page2(i,c,hm)
    # ---- sobre
    Z = X.A; tr = [hm,(U["about"][i],None)]
    body = ph(i,tr,Z["h1"][i],"","") + f'''<section class="sec" data-th="l"><div class="wrap"><p class="def rv">{Z["d"][i]}</p><p class="lead rv" style="margin-top:28px">{Z["d2"][i]}</p></div></section>
<section class="sec gk" data-th="d" aria-labelledby="c-h"><div class="wrap"><h2 id="c-h" class="ln">{Z["ch"][i]}</h2>{tri(Z["c"],i)}</div></section>
<section class="sec g100" data-th="l" aria-labelledby="p-h"><div class="wrap"><h2 id="p-h" class="ln">{Z["ph"][i]}</h2>{tri(Z["p"],i)}</div></section>
<section class="sec g900" id="seguranca" data-th="d" aria-labelledby="s-h"><div class="wrap mtd"><div class="mtd-l"><h2 id="s-h" class="ln">{Z["sh"][i]}</h2><p class="lead rv" style="margin-top:24px">{Z["sl"][i]}</p><a class="lnk" style="margin-top:22px" href="{u(i,"legal")}">{Z["slk"][i]} {ARR}</a></div><ul class="grd">{"".join(f'<li class="rv"><h3>{a[i]}</h3><p>{b[i]}</p></li>' for a,b in Z["s"])}</ul></div></section>
<section class="sec" data-th="l" aria-labelledby="e-h"><div class="wrap two"><h2 id="e-h" class="ln">{Z["eh"][i]}</h2><dl class="dl">{"".join(f"<div><dt>{a[i]}</dt><dd>{b[i]}</dd></div>" for a,b in Z["e"])}<div><dt>{C["email"][i]}</dt><dd><a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></dd></div></dl></div></section>
<section class="sec g100" data-th="l" aria-labelledby="q-h"><div class="wrap faqg"><h2 id="q-h" class="ln">{Z["qh"][i]}</h2>{faq(Z["q"],i)}<div class="fq-a">{askbox(i)}</div></div></section>'''
    page(i,"about",Z["title"][i],Z["desc"][i],body,[bcld(i,tr,"about"),{"@type":"AboutPage","url":SITE+u(i,"about"),"mainEntity":{"@id":SITE+"/#org"},"about":{"@id":SITE+"/#org"}},faqld(Z["q"],i)])
    # ---- contato
    tr = [hm,(U["contact"][i],None)]; opt = f'<small>({C["opt"][i]})</small>'
    so = f'<option value="">{C["ch"][i]}</option><option value="unsure" data-front="Ainda não sei" data-pt="Ainda não sei">{C["un"][i]}</option>'
    for k,(nm,_,f) in FRONT.items(): so += f'<optgroup label="{nm[i]}"><option value="{k}" data-front="{f}" data-pt="{f}: quer ajuda para escolher">{nm[i]}: {C["gen"][i]}</option>' + (f'<option value="essential" data-front="{f}" data-pt="Site Essencial">{X.ESS["form"][i]}</option>' + "".join(f'<option value="{b["id"]}" data-front="{f}" data-pt="{b["n"][0]}">{b["n"][i]}</option>' for b in PR.DL.BD["p"]) if k=="presence" else "") + "".join(f'<option value="{s}" data-front="{f}" data-pt="{e(v["n"][0]+" ("+v["tec"][0]+")")}">{v["n"][i]}</option>' for s,v in ([(s,info(s)) for s in PAGES3]+[(s,v) for s,v in SVC.items() if s not in PR.INFO] if k=="presence" else SVC.items()) if v.get("f",k)==k) + "</optgroup>"
    form = f'''<form id="lead" novalidate aria-label="{C["fh"][i]}" data-ok="{u(i,"thanks")}"><div class="fg"><div class="fd full"><label for="f-s">{C["so"][i]}</label><select id="f-s" name="solution" required>{so}</select></div>
<div class="fd full"><label for="f-m">{C["msg"][i]}<small class="hn">{C["hint"][i]}</small></label><textarea id="f-m" name="message" required maxlength="3000"></textarea></div>
<div class="fd"><label for="f-n">{C["name"][i]}</label><input id="f-n" name="name" autocomplete="name" required maxlength="120"></div><div class="fd"><label for="f-e">{C["email"][i]}</label><input id="f-e" name="email" type="email" inputmode="email" autocomplete="email" required maxlength="160"></div>
<div class="fd"><label for="f-c">{C["co"][i]} {opt}</label><input id="f-c" name="company" autocomplete="organization" maxlength="160"></div><div class="fd"><label for="f-p">{C["country"][i]}</label><select id="f-p" name="country" required><option value="">{C["ch"][i]}</option>{"".join(f'<option value="{a}">{b[i]}</option>' for a,b in C["cs"])}</select></div>
<div class="fd full"><label for="f-b">{C["bud"][i]} {opt}</label><select id="f-b" name="budget"><option value="">{C["nb"][i]}</option>{"".join(f'<option value="{b}" data-c="{a}">{t[i]}</option>' for a,b,t in C["b"])}</select></div>
<div class="fd full"><label class="ck"><input type="checkbox" name="consent" required><span>{C["ck"][i].replace("{privacy}",u(i,"privacy"))}</span></label></div></div>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><div class="fts"></div><p id="ferr" class="er" role="alert" tabindex="-1" hidden style="margin-top:20px"></p><p class="small" style="margin-top:22px">{C["free"][i]}</p><div class="acts" style="margin-top:18px"><button type="submit" class="btn">{C["send"][i]}</button></div></form>'''
    body = f'''<section class="ct"><div class="ct-l" data-th="d"><div>{crumbs(i,tr)}<h1>{C["h1"][i]}</h1><p class="lead">{C["lead"][i]}</p></div></div><div class="ct-n" data-th="d"><div><h2 class="nxh">{C["sth"][i]}</h2>{nxt(i)}<p class="small" style="margin-top:34px">{C["or_"][i]}<br><a style="color:#fff;font-size:1.1rem;display:inline-flex;min-height:44px;align-items:center" href="mailto:contato@dasontech.dev">contato@dasontech.dev</a></p></div></div><div class="ct-r" data-th="l">{form}</div></section>'''
    page(i,"contact",C["title"][i],C["desc"][i],body,[bcld(i,tr,"contact"),{"@type":"ContactPage","url":SITE+u(i,"contact")}],final=False,bar=False,ig=False,txt={"q":{k:OX.UI[k][i] for k in ("qh","qr","qe","qm","evl")},"form":C["er"][i],"seg":{x[0]:x[2][i] for x in X.SECT["i"]}})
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
INDEXED = ["index","solutions","calculator",*SVCP,"projects",*["projects/"+c["slug"] for c in CS.CASES],"about","contact",*legal.SLUGS]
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
        L = ["/pt / 301","/pt/ / 301",*[f"/demo/felicita{x} /projects/felicita 301" for x in ("","/","/index.html","/aluna","/aluna/","/raio-x","/raio-x/")],*[f"/demo/felicita-pilates{x} /projects/felicita 301" for x in ("","/","/index.html","/raio-x","/raio-x/","/raio-x/index.html")]]  # sem "*": depois de uma regra com curinga, a Cloudflare conta todas como dinâmicas (limite 100)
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

/llms.txt
  Content-Type: text/plain; charset=utf-8

/thanks
  X-Robots-Tag: noindex

https://:projeto.:conta.workers.dev/*
  X-Robots-Tag: noindex
""")
    else:
        for a,z in RD.items(): redir(a+".html", z)
        for a in ("","aluna/","raio-x/"): redir(f"demo/felicita/{a}index.html", "/projects/felicita.html")
        for a in ("","raio-x/"): redir(f"demo/felicita-pilates/{a}index.html", "/projects/felicita.html")  # endereços antigos; as demonstrações estão em /demo/felicita-pilates/
    day = datetime.date.today().isoformat(); sm = ""; LMF = os.path.join(HERE,"lastmod.json"); LM = json.load(open(LMF)) if os.path.exists(LMF) else {}
    def lm(i, s):
        t = open(os.path.join(OUT,LP[i]+s+".html"),encoding="utf-8").read(); m = re.sub(r"<[^>]+>"," ",t[t.index("<title>"):t.index("</title>")]+t[t.index('<main id="main">'):t.index("</main>")]); k = LP[i]+s; h = __import__("hashlib").md5(re.sub(r"\s+"," ",m).encode()).hexdigest()
        if LM.get(k,[0])[0] != h: LM[k] = [h,day]
        return LM[k][1]
    for s in INDEXED:
        for i in range(3): sm += f"<url><loc>{SITE+u(i,s)}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE+u(k,s)}"/>' for h,k in [("pt",0),("en",1),("es",2),("x-default",0)]) + f"<lastmod>{lm(i,s)}</lastmod></url>\n"
    open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+sm+"</urlset>\n")
    json.dump(LM,open(LMF,"w"),indent=0,sort_keys=True)
    open(OUT+"/llms.txt","w",encoding="utf-8").write(f"# DASON\n\n> {X.A['d'][0]}\n\n{X.A['dis'][0]}\n\n## Soluções\n\n" + "".join(f"- [{info(s)['n'][0]}]({SITE+u(0,s)}): {strip(info(s)['d'][0])}\n" for s in SVCP) + f"\n## Empresa\n\n- [Sobre a DASON]({SITE+u(0,'about')}): quem é, para quem trabalha e como decide\n- [Soluções e valores de partida]({SITE+u(0,'solutions')})\n- [Quanto custa: calculadora de estimativa]({SITE+u(0,'calculator')})\n- [Projetos realizados]({SITE+u(0,'projects')})\n" + "".join(f"- [Case {c['n']}]({SITE+u(0,'projects/'+c['slug'])}): {c['desc'][0]}\n" for c in CS.CASES) + f"- [Contato e diagnóstico gratuito]({SITE+u(0,'contact')})\n\n## Perguntas\n\n" + "".join(f"### {q[0]}\n\n{a[0]}\n\n" for q,a in X.A["q"]) + f"## Outros idiomas\n\n- [English]({SITE}/en/)\n- [Español]({SITE}/es/)\n")
    open(OUT+"/ecd02b4b883a279fdf478d616f824e30.txt","w").write("ecd02b4b883a279fdf478d616f824e30")  # chave pública do IndexNow: avisa o Bing (e as IAs que usam o Bing) das páginas novas
    open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nSitemap: {SITE}/sitemap.xml\n")
    open(OUT+"/manifest.webmanifest","w").write(json.dumps({"name":"DASON","short_name":"DASON","lang":"pt-BR","start_url":"/","display":"browser","background_color":"#FFFFFF","theme_color":"#0A0A0B","icons":[{"src":f"/icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]},indent=1))
A = os.path.join(OUT,"assets"); os.makedirs(A,exist_ok=True)
esb = shutil.which("esbuild") or os.path.join(HERE,"..","..","esb","node_modules",".bin","esbuild")
for f in ("site.css","site.js","assistant.css","assistant.js"):
    t = "\n".join(open(os.path.join(HERE,x),encoding="utf-8").read() for x in ((f,"sistema.css","vitrine.css","direcao.css","contato.css") if f=="site.css" else (f,)))
    if os.path.exists(esb): t = subprocess.run([esb,"--minify","--loader="+f.split(".")[-1]],input=t,capture_output=True,text=True,check=True).stdout
    if PREVIEW: t = t.replace("url(/fonts/","url(../fonts/").replace('url("/fonts/','url("../fonts/')
    open(os.path.join(A,f),"w",encoding="utf-8").write(t)
cfg = {"api":"https://dason-api.dandaraluciol.workers.dev","sitekey":"0x4AAAAAAGi_FwOevJTuWXDX","ga4":GA4}
if PREVIEW: cfg = {"api":"","sitekey":"","ga4":"G-PREVIA","preview":1}
open(os.path.join(A,"config.js"),"w").write("window.DASON_CFG="+json.dumps(cfg)+";")
if PREVIEW or CLEAN:
    for x in ("fonts","assets/cases","assets/r","demo"): shutil.copytree(os.path.join(REPO,x),os.path.join(OUT,x),dirs_exist_ok=True)
    for x in ("favicon.ico","favicon.png","favicon-48.png","icon-192.png","icon-512.png","apple-touch-icon.png","og-image.png","og-image-en.png","og-image-es.png")+(("manifest.webmanifest",) if PREVIEW else ()): shutil.copy(os.path.join(REPO,x),OUT)
print(len(PAGES),"páginas em",OUT)
