# ícones do site a partir de d.svg (rodar só se a marca mudar)
from playwright.sync_api import sync_playwright
from PIL import Image
import os
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../';svg=open(H+'/d.svg').read();L=Image.LANCZOS
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':512,'height':512})
    def sh(rad,sc,o):
        g.set_content(f'<style>*{{margin:0}}div{{position:relative;width:512px;height:512px;background:#0A0A0B;color:#fff;border-radius:{rad}}}svg{{position:absolute;left:256px;top:256px;transform:translate(-50%,-50%);width:{sc}px;height:{sc}px;display:block}}</style><div>{svg}</div>');g.screenshot(path=o,omit_background=True)
    sh('50%',600,'/tmp/r.png');sh('0',500,'/tmp/s.png');b.close()
r=Image.open('/tmp/r.png').convert('RGBA');s=Image.open('/tmp/s.png').convert('RGB')
bb=Image.open('/tmp/s.png').convert('L').point(lambda v:255*(v>128)).getbbox();print('centro',(bb[0]+bb[2])/2,(bb[1]+bb[3])/2)
for n in(192,512):r.resize((n,n),L).save(R+f'icon-{n}.png')
s.resize((180,180),L).save(R+'apple-touch-icon.png');r.resize((48,48),L).save(R+'favicon-48.png');r.resize((192,192),L).save(R+'favicon.png');r.save(R+'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
