import json
from playwright.sync_api import sync_playwright
B='http://localhost:8765/';ok=lambda n,c:print(('OK   ' if c else 'FALHA'),n)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for l,th in(('','thanks.html'),('en/','en/thanks.html'),('es/','es/thanks.html')):
        c=b.new_context(viewport={'width':1280,'height':800});c.route('**/assets/config.js*',lambda r:r.fulfill(content_type='application/javascript',body='window.DASON_CFG={"api":"","sitekey":"","ga4":"G-TESTE"};'))
        ext=[];leads=[]
        c.route('**googletagmanager**',lambda r:(ext.append(r.request.url),r.fulfill(body='')))
        c.route('**formspree**',lambda r:(leads.append(json.loads(r.request.post_data)),r.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body='{"ok":true}')))
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        g.goto(B+l+('?utm_source=instagram&utm_campaign=teste'));g.wait_for_timeout(6000)
        ok(l+' banner aparece, nada do Google antes',g.is_visible('#ck') and not ext and 'dataLayer' not in g.evaluate('Object.keys(window).join()'))
        ok(l+' opcional desmarcado',not g.is_checked('#ck-a'))
        g.click('[data-ck=none] >> visible=true');g.reload();g.wait_for_timeout(1500);ok(l+' rejeitar persiste, sem Google',not g.is_visible('#ck') and not ext)
        g.goto(B+l+'?utm_source=instagram&utm_campaign=teste');g.wait_for_timeout(500)
        g.evaluate("scrollTo(0,99999)");g.click('footer [data-ck-open]');g.check('#ck-a');g.click('[data-ck=save]');g.wait_for_timeout(200);ok(l+' reabrir e permitir carrega GA',len(ext)==1)
        g.goto(B+l+'contact.html?s=custom-software');g.wait_for_timeout(500);ok(l+' solucao pre-selecionada',g.input_value('#f-s')=='custom-software')
        g.click('button[type=submit]');ok(l+' valida e foca',g.evaluate("document.activeElement.name")=='message' and g.locator('.fd .er').count()==5)
        g.fill('#f-m','Teste local');g.fill('#f-n','Ana');g.fill('#f-e','ana@x.com');g.select_option('#f-p','Portugal');ok(l+' faixa em euro',g.locator('#f-b option:not([disabled])').count()==5)
        g.select_option('#f-b',index=5);g.check('[name=consent]');g.click('button[type=submit]');g.wait_for_url('**/'+th);g.wait_for_timeout(500)
        ev=lambda:g.evaluate("(window.dataLayer||[]).map(a=>a[1])")
        ok(l+' envio e origem',len(leads)==1 and 'utm_source=instagram' in leads[0]['message'] and leads[0]['need']=='Operação');n1=ev().count('generate_lead');g.reload();g.wait_for_timeout(400);ok(l+' conversao unica',n1==1 and ev().count('generate_lead')==0)
        if not l: print(leads[0])
        ok(l+' sem erros js',not er);c.close()
    # falha de envio
    c=b.new_context();c.route('**formspree**',lambda r:r.abort());c.route('**dason-api**',lambda r:r.abort());c.route('**challenges**',lambda r:r.abort());g=c.new_page();g.goto(B+'contact.html');g.select_option('#f-s','unsure');g.fill('#f-m','x');g.fill('#f-n','A');g.fill('#f-e','a@b.co');g.select_option('#f-p','Brasil');g.check('[name=consent]');g.click('button[type=submit]');g.wait_for_timeout(2500);ok('falha de envio avisa',g.is_visible('#ferr') and 'contato@' in g.inner_text('#ferr'));c.close()
    # redirecionamentos
    c=b.new_context();g=c.new_page()
    for a,z in(('diagnostic.html','contact.html'),('sales-copilot.html','crm-sales-management.html'),('es/how-we-work.html','es/'),('pt/video-editing-production.html','solutions.html')): g.goto(B+a+'?ref=x');g.wait_for_url('**/'+z+'*');ok('redireciona '+a,g.url.endswith(z+'?ref=x'))
    # sem JS e movimento reduzido
    c=b.new_context(java_script_enabled=False);g=c.new_page();g.goto(B);ok('sem JS: conteudo visivel',g.is_visible('#proj-h') and not g.is_visible('.intro'))
    c=b.new_context(reduced_motion='reduce');g=c.new_page();g.goto(B);ok('mov. reduzido: sem abertura e sem cursor',not g.is_visible('.intro') and g.locator('.cur').count()==0)
    # abertura so uma vez + teclado
    c=b.new_context(viewport={'width':1280,'height':800});g=c.new_page();g.goto(B);a=g.is_visible('.intro');g.goto(B+'about.html');g.goto(B);ok('abertura uma vez por visita',a and not g.is_visible('.intro'))
    g.keyboard.press('Tab');ok('pular para conteudo',g.evaluate("document.activeElement.className")=='skip')
    for _ in range(2): g.keyboard.press('Tab')
    g.keyboard.press('Enter');ok('menu por teclado',g.get_attribute('.dd-b','aria-expanded')=='true');g.keyboard.press('Escape');ok('Esc fecha',g.get_attribute('.dd-b','aria-expanded')=='false')
    g.focus('#nt-presence');g.keyboard.press('ArrowDown');g.wait_for_timeout(100);ok('abas por setas',g.is_visible('#np-sales'))
    # assistente abre
    g.click('.dx-fab');g.wait_for_timeout(500);ok('assistente abre',g.is_visible('.dx-panel'));g.screenshot(path='shots/asst.png')
    # instagram depois de interesse
    c=b.new_context(viewport={'width':1280,'height':800});g=c.new_page();g.clock.install();g.goto(B+'about.html');g.clock.run_for(3000);g.is_visible('#ck') and g.click('[data-ck=none] >> visible=true');g.clock.run_for(45000);g.evaluate("scrollTo(0,document.body.scrollHeight*.7)");g.wait_for_timeout(500);g.clock.run_for(500);ok('convite instagram',g.is_visible('.ig'))
    b.close()
