#!/usr/bin/env python3
"""Telas do case Felicitá, fotografadas das páginas reais e das demonstrações, sem ampliar nenhuma imagem.
Computador: janela de 1120 x 700 em 2x (2240 px). Celular vendo a tela de computador: janela de 860 x 538 em 2x, para o texto
não ficar minúsculo (1000 x 625 no site e no app da aluna, que mudam de layout abaixo disso). Tela de celular: 390 x 844 em 3x. Cada foto é reduzida (Lanczos) nas larguras de D, T e M.
Uso: servir este repositório em :8765 e o felicita-pilates em :8766; python3 _build/make_case_shots.py PASTA_BRUTA
Trocou a imagem? Suba o número V em build.py e aqui: o navegador guarda o arquivo por 30 dias."""
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright
V = "v3"; D = (640,800,960,1280,1600,2240); T = (640,960,1280,1720); M = (180,240,320,480)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "cases")
RAW = sys.argv[1]; os.makedirs(RAW, exist_ok=True)
F, X = "http://localhost:8766/", "http://localhost:8765/demo/felicita/"
top = "([s,o])=>scrollTo({top:document.querySelector(s).getBoundingClientRect().top+scrollY-o,behavior:'instant'})"
def site(sel, od, om):
    def f(g, m):
        g.goto(F); g.wait_for_timeout(4000)
        for y in range(0, g.evaluate("document.documentElement.scrollHeight"), 500): g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})"); g.wait_for_timeout(100)
        for _ in range(3): g.evaluate(top, [sel, om if m else od]); g.wait_for_timeout(2200)
    return f
def view(h, act=None):
    def f(g, m):
        g.goto("about:blank"); g.goto(X+"#"+h); g.wait_for_timeout(900)
        if act: act(g, m)
    return f
def agente(g, m):
    g.click("text=Quer marcar a avaliação"); g.wait_for_timeout(2500)
    for x in ("me chamo Teresa", "1"): g.fill("#cin", x); g.press("#cin", "Enter"); g.wait_for_timeout(2500)
    g.evaluate("()=>{document.activeElement.blur();scrollTo({top:0,behavior:'instant'})}")
    if g.viewport_size["width"] < 1100: g.evaluate(top, [".phone", 60 if m else 14])
def copiloto(g, m):
    g.click("[data-ct=ana]"); g.wait_for_timeout(300); g.click("[data-c='1']"); g.wait_for_timeout(300); g.click("#anaGo"); g.wait_for_timeout(5000)
    g.evaluate("scrollTo({top:0,behavior:'instant'})")
    if m: g.evaluate(top, ["#anaGo", 30])
def aluna(g, m): g.goto(X+"aluna/"); g.wait_for_timeout(1200)
def raio(g, m):
    g.goto(X+"raio-x/"); g.wait_for_timeout(900)
    g.evaluate("()=>{const h=[...document.querySelectorAll('h2')].find(x=>/Antes e depois/.test(x.textContent));scrollTo({top:h.getBoundingClientRect().top+scrollY-28,behavior:'instant'})}")
SHOTS = {"site":site("#stage",93,98),"cuida":site("#neuclecia",66,50),"agente":view("agente",agente),"crm":view("crm"),"copiloto":view("copiloto",copiloto),
 "auto":view("auto",lambda g,m:(g.click("[data-run] >> nth=0"),g.wait_for_timeout(7000),g.evaluate("scrollTo({top:0,behavior:'instant'})"))),"paineis":view("gestao"),"aluna":aluna,"integra":view("painel"),"raio":raio}
def save(im, name, widths):
    for w in widths:
        o = im if w == im.width else im.resize((w, round(w*im.height/im.width)), Image.LANCZOS, reducing_gap=None)
        o.save(f"{OUT}/{name}-{V}-{w}.webp", quality=90, method=6, use_sharp_yuv=True)
only = sys.argv[2:]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for k, w, h, d, L in (("d",1120,700,2,D),("t",860,538,2,T),("m",390,844,3,M)):
        c = b.new_context(viewport={"width":w,"height":h}, device_scale_factor=d, is_mobile=k=="m", has_touch=k=="m", locale="pt-BR", timezone_id="America/Maceio")
        for n, f in SHOTS.items():
            if only and n not in only: continue
            g = c.new_page()
            if k == "t" and n in ("site","cuida","aluna"): g.set_viewport_size({"width":1000,"height":625})
            f(g, k == "m"); g.wait_for_timeout(900); r = f"{RAW}/{n}-{k}.png"; g.screenshot(path=r, timeout=90000); g.close()
            save(Image.open(r).convert("RGB"), f"felicita-{n}-{k}", L); print(n, k)
        c.close()
    b.close()
