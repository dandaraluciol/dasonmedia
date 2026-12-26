#!/usr/bin/env python3
"""Imagens fixas do 3D (abertura e necessidades), fotografadas da própria cena em 3x e reduzidas.
Uso: python3 _build/build.py; servir o repositório em http://localhost:8765; python3 _build/make_stills.py
Refazer sempre que 3d.js ou as telas em assets/r/t/ mudarem: a imagem fixa e o 3D precisam coincidir."""
import base64, io, os
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "r")
Z = 1.16
JOBS = [("h","h",0,1440,(960,960)),("hm","h",0,390,(640,640)),("n1","n",0,1440,(980,843)),("n2","n",1,1440,(980,843)),("n3","n",2,1440,(980,843))]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for name, kind, i, w, (W, H) in JOBS:
        c = b.new_context(viewport={"width":w,"height":1000}, device_scale_factor=3, reduced_motion="reduce"); g = c.new_page()
        g.add_init_script("window.DASON_FORCE3D=1"); g.goto("http://localhost:8765/404.html")
        g.add_script_tag(url="/assets/3d.js")
        d = g.evaluate("""([k,i,W,H])=>new Promise(ok=>{document.body.innerHTML='<div id=x style="position:fixed;left:0;top:0;width:'+W+'px;height:'+H+'px"></div>';const h=document.getElementById('x');
          const a=DASON3D.start({host:h,base:'/assets/r/',kind:k,first:i,vis:()=>false,after:()=>{}});
          const t=setInterval(()=>{if(!h.classList.contains('gl-on'))return;clearInterval(t);setTimeout(()=>{const w=a.world;w.r.render(w.s,w.cam);ok(w.r.domElement.toDataURL('image/png'))},600)},200)})""", [kind, i, W, H])
        im = Image.open(io.BytesIO(base64.b64decode(d.split(",")[1]))).convert("RGBA"); fw, fh = im.size; cw, ch = round(fw/Z), round(fh/Z)
        im = im.crop(((fw-cw)//2, (fh-ch)//2, (fw-cw)//2+cw, (fh-ch)//2+ch)).convert("RGBa")
        for s in ((640,1280) if name == "hm" else (640,1280,1920,2560)):
            o = im.resize((s, round(s*H/W)), Image.LANCZOS).convert("RGBA"); f = f"{R}/{name}-{s}.webp"; o.save(f, quality=86, alpha_quality=95, method=6); print(os.path.basename(f), o.size, os.path.getsize(f)//1024, "KB")
        c.close()
    b.close()
