#!/usr/bin/env python3
"""Instagram do Felicitá, tela "Hoje" do comparador: representação do perfil proposto com a identidade do site atual.
Uso: python3 make_instagram.py PASTA_FELICITA BASE.png SAIDA.png   (BASE = tela anterior a 1442 px; só destaques, logo e posts mudam)"""
import sys,os,base64
from playwright.sync_api import sync_playwright
F,B,O=sys.argv[1:4]; d=lambda p,t:f"data:{t};base64,"+base64.b64encode(open(p,'rb').read()).decode()
fo=lambda n,f,w,s:f'@font-face{{font-family:{n};src:url({d(f"{F}/f/{f}","font/woff2")});font-weight:{w};font-style:{s}}}'
L=d(F+"/m/logo.svg","image/svg+xml"); LC=d(F+"/m/logo-claro.svg","image/svg+xml"); IM=lambda n:d(f"{F}/m/{n}.webp","image/webp")
ic=['<path d="M3 13c3-6 6-6 9 0s6 6 9 0"/>','<path d="M12 20S4 15 4 9.300A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 8 2.300C20 15 12 20 12 20z"/>','<path d="M12 3.500c3.500 4.200 5.500 7 5.500 10a5.500 5.500 0 0 1-11 0c0-3 2-5.800 5.500-10z"/>','<path d="M4 20V12a8 8 0 0 1 16 0v8M9 20v-7a3 3 0 0 1 6 0v7M3 20h18"/>','<path d="m5 12.500 4.500 4.500L19 7.500"/>']
co=[("#ECE5D8","#1F3B2E"),("#1F3B2E","#F4EFE7"),("#EFE4D6","#7E6236"),("#FBF8F3","#1F3B2E"),("#A88452","#fff")]
xs=[106.7,293,478.5,663.5,848.5]
H="".join(f'<i class="h" style="left:{x-67}px;background:{b};color:{c}"><svg viewBox="0 0 24 24">{p}</svg></i>' for x,(b,c),p in zip(xs,co,ic))
S=f'''<style>{fo("C","cormorant-500.woff2","500","normal")}{fo("C","cormorant-500i.woff2","500","italic")}{fo("J","jost.woff2","300 700","normal")}
*{{box-sizing:border-box;margin:0}}body{{width:961px;height:1622px;position:relative;overflow:hidden;font-family:J}}.bg{{position:absolute;inset:0;width:961px;height:1622px}}
.h{{position:absolute;top:853px;width:134px;height:134px;border-radius:50%;display:grid;place-items:center;outline:0}}.h svg{{width:58px;fill:none;stroke:currentColor;stroke-width:1.300;stroke-linecap:round;stroke-linejoin:round}}
.lg{{position:absolute;left:40px;top:143px;width:206px;height:206px;border-radius:50%;background:#fff;display:grid;place-items:center}}.lg img{{width:138px}}
.p{{position:absolute;top:1195px;height:427px;width:319.500px;padding:22px 20px;overflow:hidden;font-family:C;font-weight:500}}.p small{{position:absolute;left:20px;bottom:20px;font:600 10.500px J;letter-spacing:.14em;text-transform:uppercase}}.p .l{{width:56px;display:block}}em{{font-style:italic}}</style>
<img class="bg" src="{d(B,"image/png")}"><span class="lg"><img src="{L}"></span>{H}
<div class="p" style="left:0;background:#1F3B2E;color:#F4EFE7"><img class="l" src="{LC}"><div style="position:absolute;left:20px;right:20px;top:78px;height:196px;border-radius:140px 140px 14px 14px;overflow:hidden"><img src="{IM("sala-aparelhos")}" style="width:100%;height:100%;object-fit:cover"></div><p style="position:absolute;left:20px;right:14px;top:288px;font-size:29px;line-height:1.02">Movimento que traz <em style="color:#D2B587">felicidade</em> para cada fase da vida.</p><small style="color:#D2B587">Pilates com fisioterapeuta</small></div>
<div class="p" style="left:320.700px;background:#F4EFE7;color:#1F3B2E"><img class="l" src="{L}"><p style="margin-top:14px;font-size:150px;line-height:.8;font-variant-numeric:lining-nums">4<em style="font-size:40px;color:#7E6236"> alunos</em></p><p style="margin-top:26px;font-size:29px;line-height:1.05;width:200px">por horário, com a fisioterapeuta ao seu lado.</p><img src="{IM("aparelhos")}" style="position:absolute;right:18px;bottom:48px;width:96px;height:128px;object-fit:cover;border-radius:60px 60px 10px 10px"><small style="color:#7E6236">Marechal Deodoro · AL</small></div>
<div class="p" style="left:641.500px;background:linear-gradient(160deg,#EFE4D6,#E3D3BC);color:#1F3B2E"><img class="l" src="{L}"><p style="margin-top:44px;font-size:38px;line-height:1">Sua primeira visita começa com uma <em>avaliação gratuita.</em></p><span style="display:inline-block;margin-top:28px;background:#1F3B2E;color:#fff;font:600 14px J;padding:11px 18px;border-radius:99px">Agende pelo link da bio</span><small style="color:#7E6236">Felicitá Studio Pilates</small></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); g=b.new_page(viewport={"width":961,"height":1622},device_scale_factor=1442/961); g.set_content(S); g.wait_for_timeout(900); g.screenshot(path=O); b.close()
