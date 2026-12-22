# demonstrações, seção de necessidade e abertura
PX='''()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>{const s=document.querySelector('.stage'),c=s.querySelector('canvas');s.scrollIntoView({block:'center',behavior:'instant'});if(!s.classList.contains('gl-on')){const q=s.querySelector('.cur-s');return r(q&&getComputedStyle(q).opacity==='1'?999:0)}if(!c.height||getComputedStyle(c).opacity<.9)return r(0);const t=document.createElement('canvas');t.width=60;t.height=50;const x=t.getContext('2d');x.drawImage(c,0,0,60,50);const d=x.getImageData(0,0,60,50).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>20)n++;r(n)})))'''
from playwright.sync_api import sync_playwright
B='http://localhost:8765/';ok=lambda n,c,x='':print(('OK   ' if c else 'FALHA'),n,'' if c else x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for l in('','en/','es/'):
        for w in(390,1280,1440):
            m=w<800;c=b.new_context(viewport={'width':w,'height':844 if m else 900},is_mobile=m,has_touch=m);g=c.new_page();er=[];g.add_init_script('window.DASON_FORCE3D=1');g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status==404 else 0)
            g.goto(B+l);g.wait_for_timeout(8000);n=f'{l or "pt/"} {w} '
            ok(n+'abertura carregou a sequencia',g.locator('.scene .seq.gl-on').count()==1)
            if not m:
                h=lambda x,y:(g.mouse.move(x,y),g.wait_for_timeout(2500),g.screenshot(clip={'x':700,'y':120,'width':560,'height':420}))[-1]
                from PIL import Image,ImageChops;import io
                dif=lambda a,b2:sum(ImageChops.difference(Image.open(io.BytesIO(a)).convert('L'),Image.open(io.BytesIO(b2)).convert('L')).histogram()[40:])
                ok(n+'cursor gira na horizontal',dif(h(60,400),h(660,400))>4000);ok(n+'cursor gira na vertical',dif(h(640,60),h(640,790))>4000)
                g.click('.layers button >> nth=3');ok(n+'camada operacao',g.get_attribute('.layers button >> nth=3','aria-pressed')=='true')
            for k in(1,2,0): g.click(f'.need-t [role=tab] >> nth={k}');g.wait_for_timeout(2500);ok(n+f'necessidade {k} desenhada',g.evaluate(PX)>300,g.evaluate(PX))
            T=g.locator('.tabs').first.locator('[role=tab]')
            T.nth(0).click();d=g.locator('.demo:visible');d.locator('.sw').nth(2).click();g.wait_for_timeout(300);ok(n+'loja troca acabamento','ebano' in d.locator('.s-im img').get_attribute('src'));d.locator('.add').click();ok(n+'loja sacola',d.locator('.bagn').inner_text()=='1');d.locator('.demo-t .chip').nth(1).click();ok(n+'busca',d.locator('.s-srch').is_visible())
            T.nth(1).click();g.wait_for_timeout(300);d.locator('.demo-t .chip').nth(2).click();g.wait_for_timeout(9000);ok(n+'agente conversa',d.locator('.msg').count()>=2 and d.locator('.lg2 li').count()>=1,d.locator('.msg').count())
            T.nth(2).click();g.wait_for_timeout(200)
            q=lambda:[int(x) for x in d.locator('.col h5 span').all_inner_texts()];a=q();d.locator('.go').click();g.wait_for_timeout(700);ok(n+'crm avanca',q()==[a[0],a[1]-1,a[2]+1,a[3]],q());d.locator('.use').click();ok(n+'copiloto rascunho',d.locator('.dr').is_visible() and '{' not in d.locator('.dr').inner_text())
            T.nth(3).click();g.wait_for_timeout(200);d.locator('.demo-t .chip').nth(0).click();ok(n+'fluxo antes',d.locator('.run').is_disabled());d.locator('.demo-t .chip').nth(1).click();d.locator('.run').click();g.wait_for_timeout(4700);ok(n+'fluxo completo',d.locator('.fl li.dn').count()==6)
            T.nth(4).click();g.wait_for_timeout(200);a=d.locator('.kp b').first.inner_text();d.locator('.win .chip').nth(2).click();ok(n+'painel filtra',a!=d.locator('.kp b').first.inner_text())
            ok(n+'sem erros',not er,er[:3]);c.close()
    b.close()
