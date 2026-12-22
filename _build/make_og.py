# Gera as imagens de compartilhamento (precisa de Playwright e do servidor local na porta 8765, na raiz do repositório)
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
T=[("","Do primeiro passo digital à estrutura que sustenta o <i>crescimento.</i>"),("-en","From the first digital step to the structure that sustains <i>growth.</i>"),("-es","Del primer paso digital a la estructura que sostiene el <i>crecimiento.</i>")]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"));g=b.new_page(viewport={"width":1200,"height":630})
    for s,t in T:
        g.goto("http://localhost:8765/404.html")
        g.set_content('''<base href="http://localhost:8765/"><style>@font-face{font-family:S;src:url(/fonts/instrument-serif-400.woff2)}@font-face{font-family:S;font-style:italic;src:url(/fonts/instrument-serif-400-italic.woff2)}*{margin:0;box-sizing:border-box}.b{font-family:S;width:1200px;height:630px;background:#fff;position:relative;isolation:isolate;overflow:hidden}.o{position:absolute;width:620px;height:620px;border-radius:50%;background:#0a0a0b;right:-90px;top:5px}.t{position:absolute;inset:0;padding:64px 70px;color:#fff;mix-blend-mode:difference;display:flex;flex-direction:column;justify-content:space-between}.l{font-size:64px;line-height:1}h1{font-weight:400;font-size:94px;line-height:.97;letter-spacing:-.02em;max-width:960px}</style><div class=b><div class=o></div><div class=t><div class=l><i>D</i>ason.</div><h1>'''+t+"</h1></div></div>")
        g.wait_for_timeout(700);g.screenshot(path=R+f"og-image{s}.png")
    b.close()
