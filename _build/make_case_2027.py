#!/usr/bin/env python3
"""Telas e vídeos dos cases Felicitá, Dr. Álvaro e Rosa de Sarón, fotografados e gravados das versões atuais dos sites (01/01/2027).
Nada é montado nem ampliado. Ocultos na captura: registro profissional, valores, endereço e botões flutuantes.
Servir: este repositório em :8765, felicita-pilates em :8766, Dr. Álvaro em :8772, Rosa de Sarón em :8773.
  python3 make_case_2027.py fotos PASTA [nome ...]      depois: make_case_films.py fotos PASTA
  python3 make_case_2027.py videos PASTA nome:d nome:m   depois: make_case_films.py videos PASTA"""
import os, sys, time
from playwright.sync_api import sync_playwright
import make_case_records as R
U = dict(fel="http://localhost:8766/", alv="http://localhost:8772/", rosa="http://localhost:8773/", demo="http://localhost:8765/demo/felicita-pilates/")
CSS = dict(
 fel=".sv-p,.svd .p,.svd-p,.trow .p{visibility:hidden!important}#invite,#feliBtn,#waFab,#progress,#mbar,.mbar,.cue{display:none!important}.h-plate span:nth-of-type(1),.kp-cred span:nth-child(2){display:none!important}",
 alv=".reg,.hero dl div:nth-child(2),.desce,.fixo{display:none!important}", rosa=".zap{display:none!important}.onde .info{display:none!important}.onde .mapa{height:100%!important;min-height:300px}footer *{visibility:hidden!important}", demo="")
TOP = "([s,o])=>{const e=document.querySelector(s);scrollTo({top:e.getBoundingClientRect().top+scrollY-o,behavior:'instant'})}"
NOP = "()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode())if(/R\\$\\s*\\d/.test(n.data)&&n.parentElement.closest('.sv-card,.tcat,.trow,.svd'))(n.parentElement.closest('[class*=pr],.sv-v')||n.parentElement).style.visibility='hidden'}"
def warm(g):
    H = g.evaluate("document.documentElement.scrollHeight")
    for y in range(0, H, 450): g.evaluate("y=>scrollTo({top:y,behavior:'instant'})", y); g.wait_for_timeout(110)
    g.wait_for_timeout(900)
def at(path, sel, od, om, act=None, wait=2600):
    def f(g, m, base):
        g.goto("about:blank"); g.goto(base+path); g.add_style_tag(content=CSS[f.b]); g.wait_for_timeout(5000)
        if sel: warm(g)
        if f.b == "fel": g.evaluate(NOP)
        if act: act(g, m)
        for _ in range(2): g.evaluate(TOP, [sel or "body", (om if m else od) if sel else 0]); g.wait_for_timeout(wait)
    return f
def view(h, act=None):
    def f(g, m, base):
        g.goto("about:blank"); g.goto(base+h); g.wait_for_timeout(8500 if "../" in h else 1000)
        if act: act(g, m); g.wait_for_timeout(500)
    return f
def agente(g, m):
    g.click("text=Quer marcar a avaliação"); g.wait_for_timeout(2500)
    for x in ("me chamo Teresa", "1"): g.fill("#cin", x); g.press("#cin", "Enter"); g.wait_for_timeout(2500)
    g.evaluate("()=>{document.activeElement.blur();scrollTo({top:0,behavior:'instant'})}")
    if g.viewport_size["width"] < 1100: g.evaluate(TOP, [".phone", 60 if m else 14])
def copiloto(g, m):
    g.click("[data-ct=ana]"); g.wait_for_timeout(300); g.click("[data-c='1']"); g.wait_for_timeout(300); g.click("#anaGo"); g.wait_for_timeout(5000)
    g.evaluate("scrollTo({top:0,behavior:'instant'})")
    if m: g.evaluate(TOP, ["#anaGo", 30])
def auto(g, m): g.click("[data-run] >> nth=0"); g.wait_for_timeout(7000); g.evaluate("scrollTo({top:0,behavior:'instant'})")
def raio(g, m): g.evaluate("()=>{const h=[...document.querySelectorAll('h2')].find(x=>/Antes e depois/.test(x.textContent));scrollTo({top:h.getBoundingClientRect().top+scrollY-28,behavior:'instant'})}")
S = {"fel-inicio":at("",None,0,0),"fel-metodo":at("","#cats",130,420),"fel-servicos":at("","#svf",90,90),"fel-tratamentos":at("tratamentos.html",".tcat",50,60),"fel-kercinha":at("kercinha.html",None,0,0),
 "fel-agente":view("#agente",agente),"fel-crm":view("#crm"),"fel-copiloto":view("#copiloto",copiloto),"fel-auto":view("#auto",auto),"fel-paineis":view("#gestao"),"fel-aluna":view("aluna/"),"fel-integra":view("#painel"),"fel-raio":view("raio-x/",raio),
 "alv-inicio":at("",None,0,0),"alv-regioes":at("",".quando",66,60),"alv-atlas":at("",".atl",66,60),"alv-pontos":at("#acupuntura-medica",".exp-pontos",66,60),
 "rosa-inicio":at("",None,0,0),"rosa-petalas":at("","#proposta",60,70),"rosa-ano":at("","#ano",100,110),"rosa-visita":at("","#visita",150,130)}
S.update({"bia-proto":view("../beatriz-galdino/"),"alv-proto":view("../alvaro-cabral/"),"rosa-proto":view("../rosa-de-saron/")})  # conceitos demonstrativos
DEMO = {"bia-proto","alv-proto","rosa-proto"} | {"fel-"+x for x in ("agente","crm","copiloto","auto","paineis","aluna","integra","raio")}
def fotos(raw, only):
    os.makedirs(raw, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        for k,w,h,d in [x for x in (("d",1120,700,2),("t",860,538,2),("m",390,844,3)) if x[0] in os.environ.get("K","dtm")]:
            c = b.new_context(viewport={"width":w,"height":h}, device_scale_factor=d, is_mobile=k=="m", has_touch=k=="m", locale="pt-BR", timezone_id="America/Maceio")
            for n,f in S.items():
                if only and n not in only: continue
                f.b = "demo" if n in DEMO else n.split("-")[0]; g = c.new_page(); g.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:","blob:","about:")) else r.abort())
                if k == "t" and (n not in DEMO or n == "fel-aluna"): g.set_viewport_size({"width":1000,"height":625})
                f(g, k=="m", U[f.b]); g.screenshot(path=f"{raw}/{n}-{k}.png", timeout=120000); g.close(); print(n,k,flush=True)
            c.close()
        b.close()
# ---- vídeos
class F(R.F): pass
def mk(n, m, raw, path=""):
    b = n.split("-")[0]; w,h,d = (390,844,2) if m else (1280,800,1.25); return F(U[b]+path, w, h, d, f"{raw}/{n}-{'m' if m else 'd'}.mp4", css=R.CUR+CSS[b], mob=m)
def ready(f, n=14, dt=.35):
    for _ in range(n): f.g.clock.run_for(60); time.sleep(dt)
def click(f, m, q, i=0, hold=1.3):
    if m: f.g.evaluate("([q,i])=>document.querySelectorAll(q)[i].click()", [q,i]); f.roll(hold+.35)
    else: f.tap(q, i, .45); f.roll(hold)
def fel_abertura(f, m):
    """A visita inteira: abertura, método (troca de capacidade), serviços (filtro e detalhe) e a página de quem cuida."""
    R.pre(f); f.g.evaluate(NOP); f.y(0); f.skip(2.2); f.roll(1.5)
    if not m: f.mx,f.my=640,420; f.go(980,330,.9,False)
    a = f.top("#cats", 150 if not m else 430); f.scroll(0, a, 2.6); f.roll(.3); click(f, m, "#cats button", 1, .9); click(f, m, "#cats button", 3, .9)
    b = f.top("#svf", 90); f.scroll(a, b, 2.2); click(f, m, "#svf button", 2, .8); f.g.evaluate(NOP); click(f, m, ".sv-card:not([hidden]) button", 0, .05); f.g.evaluate(NOP); f.roll(1.2)
    f.g.goto(U["fel"]+"kercinha.html", wait_until="load"); f.g.add_style_tag(content=R.CUR+CSS["fel"]); R.pre(f); f.y(0); f.skip(1.6); f.roll(1.0); f.scroll(0, f.h*.7, 1.8); f.roll(.7)
def fel_corpo(f, m): R.fel_corpo(f, m)
def fel_beneficios(f, m): R.fel_beneficios(f, m)
def fel_servicos(f, m):
    R.pre(f); f.g.evaluate(NOP); f.y(f.top("#svf", 90)); f.skip(1.6); f.roll(.4)
    for i in (2,3,4): click(f, m, "#svf button", i, 1.1)
    f.g.evaluate(NOP); click(f, m, ".sv-card:not([hidden]) button", 0, .1); f.g.evaluate(NOP); f.roll(2.0)
def fel_teste(f, m):
    R.pre(f); f.y(f.top("#quiz", 130 if not m else 150)); f.skip(1.4); f.roll(.4); click(f, m, "#quiz [data-go='1']", 0, .8)
    for i in (0,1,0,1): click(f, m, "#quiz .qopt", i, .7)
    f.roll(1.6)
def alv_abertura(f, m):
    ready(f); f.skip(.2); f.roll(1.8)
    if not m:
        f.mx,f.my=640,400; f.go(1050,300,1.5,False); f.go(500,480,1.5,False)
    H = f.h; f.scroll(0, H*.95, 2.6); f.roll(.8)
def alv_atlas(f, m):
    R.pre(f); f.y(f.top(".atl", 66)); ready(f, 22, .5); f.skip(1.5); f.roll(.4)
    for r in ("cervical","ombros","lombar"): click(f, m, f".atl [data-reg={r}]", 0, 1.5)
def alv_caminho(f, m):
    R.pre(f); f.y(f.top(".exp-b", 66)); ready(f, 22, .5); f.skip(1.5); f.roll(.8)
    for i in range(1,6): click(f, m, f".exp-b [data-ir='{i}']", 0, 1.3)
def alv_pontos(f, m):
    R.pre(f); f.y(f.top(".exp-pontos", 66)); ready(f, 22, .5); f.skip(1.5); f.roll(1.0)
    click(f, m, ".exp-pontos [data-gira='3.14']", 0, 2.2); click(f, m, ".exp-pontos [data-gira='0']", 0, 2.0)
def rosa_abertura(f, m):
    ready(f, 24, .4); f.skip(2); f.roll(1.2)
    if not m:
        f.mx,f.my=500,600; f.go(900,560,1.7,False); f.go(1120,420,1.5,False); f.go(700,600,1.4,False)
    else: f.roll(3.8)
def rosa_petalas(f, m):
    R.pre(f); f.y(f.top("#proposta", 60 if not m else 70)); ready(f, 6, .2); f.skip(2); f.roll(.5)
    for i in (1,2,3,4): click(f, m, ".roda button", i, 1.05)
def rosa_ano(f, m):
    R.pre(f); f.y(f.top("#ano", 110)); ready(f, 6, .2); f.skip(2); f.roll(.5); W = f.g.evaluate("()=>{const m=document.querySelector('#meses');m.style.scrollSnapType='none';m.style.scrollBehavior='auto';return m.scrollWidth-m.clientWidth}")
    f.roll(5.2, lambda e: f.g.evaluate("x=>document.querySelector('#meses').scrollLeft=x", W*e)); f.roll(.5)
def rosa_visita(f, m):
    R.pre(f); f.y(f.top("#visita", 150 if not m else 120)); ready(f, 6, .2); f.skip(1.6); f.roll(.4)
    f.g.evaluate("document.querySelector('#v-nome').focus({preventScroll:true})")
    for c in "Marina": f.g.keyboard.type(c); f.roll(.13)
    for i in ("et2","pe1","q1"):
        if m: f.g.evaluate("i=>document.getElementById(i).click()", i); f.roll(1.0)
        else: f.tap(f"label:has(#{i})", 0, .45); f.roll(.7)
    f.roll(.8)
def videos(raw, L):
    os.makedirs(raw, exist_ok=True)
    for a in L:
        n,k = a.split(":"); f = mk(n, k=="m", raw, "#acupuntura-medica" if n in ("alv-caminho","alv-pontos") else ""); print(a, flush=True)
        try: globals()[n.replace("-","_")](f, k=="m")
        except Exception as e: print("FALHA", a, repr(e)[:400], flush=True)
        f.end()
if __name__ == "__main__": {"fotos":fotos,"videos":videos}[sys.argv[1]](sys.argv[2], sys.argv[3:])
