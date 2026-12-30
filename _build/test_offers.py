"""Calculadora: soma, regras, idiomas, envio ao formulário. Uso: python3 test_offers.py http://localhost:8791/pv/"""
import sys,re
from playwright.sync_api import sync_playwright
B=sys.argv[1]; bad=0
def ok(n,c,x=""):
    global bad; bad+=not c; print("OK   " if c else "FALHA",n,"" if c else x)
val=lambda g: g.wait_for_timeout(520) or g.inner_text(".c-v").replace("\xa0"," ")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for l in ("","en/","es/"):
        c=b.new_context(reduced_motion="reduce",viewport={'width':1280,'height':900}); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto(B+l+"website-design.html"); g.wait_for_timeout(500)
        plus=lambda i,n=1:[g.click(f'[data-a={i}] [data-q="1"]') for _ in range(n)]
        tk=lambda i:g.click(f'[data-a={i}] label')
        ok(l+"abre no Profissional",val(g)=="R$ 4.900",val(g))
        plus("page",1); tk("crm"); ok(l+"4900+690+890",val(g)=="R$ 6.480",val(g))
        plus("lang"); ok(l+"6 páginas: idioma 1.990",val(g)=="R$ 8.470",val(g))
        g.click('[data-a=page] [data-q="-1"]'); ok(l+"5 páginas: idioma 1.190",val(g)=="R$ 6.980",val(g))
        tk("agent"); g.click(".c-t"); ok(l+"mensal 340+950","1.290" in g.inner_text(".c-m"),g.inner_text(".c-m"))
        g.click(".c-all"); tk("area"); ok(l+"avaliação não soma",val(g)=="R$ 14.480",val(g))
        g.click('.cg .mkt [data-m=pt]'); ok(l+"euros 890+170+240+1390",val(g)=="2.690 €",val(g))
        g.click('.cg .mkt [data-m=br]'); g.check('input[value=ess]',force=True); ok(l+"Essencial descarta o que não cabe",val(g)=="R$ 1.190" and not g.is_visible('[data-a=lang]') and g.is_visible('.c-fp'),val(g))
        plus("page",2); ok(l+"Essencial: até 3 páginas, 350 cada",val(g)=="R$ 1.890" and g.is_disabled('[data-a=page] [data-q="1"]'),val(g))
        g.check('input[value=pro]',force=True); ok(l+"troca de base refaz o preço da página",val(g)=="R$ 6.280",val(g))
        plus("page",3); plus("lang"); tk("crm"); tk("anim"); tk("form"); ok(l+"sugestão do Premium",g.is_visible(".c-h")); g.click(".c-h button"); ok(l+"Premium já inclui integração",val(g)=="R$ 12.900" and g.is_disabled('[data-a=crm] input') and g.is_disabled('[data-a=spec] input'),val(g))
        g.click(".c-r"); ok(l+"recomeçar",val(g)=="R$ 4.900")
        g.click('.pl:nth-child(3) .btn'); g.wait_for_timeout(700); ok(l+"cartão escolhe a base",val(g)=="R$ 12.900")
        ok(l+"Pix ou cartão no resumo","18" in g.inner_text(".c-pay"))
        # projeto montado na Home com landing page abre na página certa
        g.evaluate("sessionStorage.setItem('dason-quote',JSON.stringify({s:'website-design',st:{b:'lp',a:{cat:1},m:false}}))"); g.goto(B+l+"landing-pages.html"); g.wait_for_timeout(400); ok(l+"landing page",val(g)=="R$ 2.500",val(g)); g.click('[data-pick=lpp]'); ok(l+"landing Premium",val(g)=="R$ 6.900" and g.is_disabled('[data-a=ads] input'),val(g)); g.click('[data-pick=lpe]'); ok(l+"landing Essencial",val(g)=="R$ 1.390",val(g)); tk("book"); g.click('[data-pick=lp]'); 
        g.click('.pl:nth-child(1) .pl-f summary'); ok(l+"lista completa abre",g.is_visible('.pl:nth-child(1) .pl-f ul') and g.is_visible('.pl:nth-child(2) .pl-f ul'))
        g.reload(); g.wait_for_timeout(400); ok(l+"escolhas mantidas ao recarregar",val(g)=="R$ 2.990",val(g))
        g.click(".c-go"); g.wait_for_url("**/contact.html*"); g.wait_for_timeout(500)
        ok(l+"resumo no formulário","2.990" in g.inner_text(".qb") and g.input_value("#f-s")=="landing-pages" and g.input_value("#f-p")=="Brasil",g.inner_text(".qb"))
        g.fill("#f-n","Teste"); g.fill("#f-e","t@t.com"); g.check('[name=consent]')
        g.evaluate("(()=>{var o=JSON.stringify;window.__m='';JSON.stringify=function(x){return o.apply(this,arguments)}})()")
        g.click("button[type=submit]"); g.wait_for_url("**/thanks.html*",timeout=6000); ok(l+"envia sem exigir mensagem",True)
        ok(l+"resumo apagado após envio",g.evaluate("sessionStorage.getItem('dason-quote')") is None)
        for s,sel,v in (("seo-geo-local-visibility",["cont"],"R$ 1.900"),("crm-sales-management",["copi"],"R$ 11.800"),("ai-agents-automation",["sys"],"R$ 10.000")):
            g.goto(B+l+s+".html"); g.wait_for_timeout(400)
            for x in sel: tk(x)
            ok(l+s,val(g)==v,val(g))
        g.goto(B+l+"online-stores.html"); g.wait_for_timeout(400); ok(l+"loja",val(g)=="R$ 7.900",val(g)); tk("erp"); plus("prod",2); ok(l+"loja 7.900+3.900+1.380",val(g)=="R$ 13.180",val(g)); g.click('[data-pick=shp]'); ok(l+"loja Premium inclui integração",g.is_disabled('[data-a=erp] input') and val(g)=="R$ 17.280",val(g)); g.click('.c-r'); g.click('[data-pick=she]'); ok(l+"loja Essencial",val(g)=="R$ 3.900",val(g)); g.click('.c-go'); g.wait_for_url('**/contact.html*'); g.wait_for_timeout(400); ok(l+"loja no formulário",g.is_visible('.qb') and g.input_value('#f-s')=='online-stores',g.input_value('#f-s'))
        g.goto(B+l+"seo-geo-local-visibility.html"); g.check('input[value=seoc]',force=True); ok(l+"SEO contínuo mensal","1.690/" in val(g),val(g))
        g.goto(B+l+"crm-sales-management.html"); g.click('.pl:nth-child(3) .btn'); tk("dash"); ok(l+"Vendas com IA + painel = combinação",val(g)=="R$ 17.200" and g.is_disabled('[data-a=copi] input'),val(g))
        g.goto(B+l+"custom-software.html"); g.wait_for_timeout(300); plus("roles",2); tk("port"); ok(l+"painel 5.900+2.580, portal sob avaliação",val(g)=="R$ 8.480",val(g)); g.click('[data-pick=sys]'); ok(l+"sistema 19.900+2.580",val(g)=="R$ 22.480",val(g)); g.click(".c-go"); g.wait_for_timeout(900); ok(l+"sistemas no formulário",g.is_visible(".qb"))
        g.goto(B+l+"website-design.html"); g.wait_for_timeout(300); g.click('.tm:visible >> nth=0'); ok(l+"explicação abre",g.is_visible('.tmb') and len(g.inner_text('.tmb p'))>40); g.keyboard.press('Escape'); ok(l+"Esc fecha",not g.query_selector('.tmb'))
        g.evaluate("sessionStorage.removeItem('dason-quote')"); g.goto(B+l+"index.html"); g.wait_for_timeout(900)
        ok(l+"Home não grava pedido sozinha",g.evaluate("sessionStorage.getItem('dason-quote')") is None)
        W='.wzf:not([hidden]) '; g.click('[data-go=website-design]'); g.wait_for_timeout(600); ok(l+"Home: passo 2",g.is_visible(W+'.bss') and not g.is_visible(W+'.ads') and "4.900" in g.inner_text('.wz-t'))
        g.check(W+'input[value=ess]',force=True); g.click('[data-w="1"]'); g.wait_for_timeout(500); g.click(W+'[data-a=book] label'); g.click('[data-w="1"]'); g.wait_for_timeout(900); ok(l+"Home: resumo 1.190+490","1.680" in g.inner_text(W+'.c-v'),g.inner_text(W+'.c-v'))
        g.click('[data-w="-1"]'); g.click('[data-w="-1"]'); g.click('[data-w="-1"]'); g.wait_for_timeout(300); g.click('[data-go=custom-software]'); g.wait_for_timeout(300); ok(l+"Home: sistemas com valor","5.900" in g.inner_text('.wz-t'),g.inner_text('.wz-t')); g.click('[data-w="1"]'); g.click(W+'[data-a=roles] [data-q="1"]'); g.click('[data-w="1"]'); g.wait_for_timeout(300); g.click(W+'.c-go'); g.wait_for_url('**/contact.html*'); g.wait_for_timeout(500); ok(l+"Home leva ao formulário",g.is_visible('.qb') and g.input_value('#f-s')=='custom-software')
        g.evaluate("sessionStorage.removeItem('dason-quote')"); g.goto(B+l+"calculator.html"); g.wait_for_timeout(300); ok(l+"Quanto custa: 7 objetivos",len(g.query_selector_all('.wz-g [data-go]'))==7)
        for s,v in (("landing-pages","2.500"),("online-stores","7.900"),("crm-sales-management","4.900"),("custom-software","5.900")):
            g.click(f'[data-go={s}]'); g.wait_for_timeout(700); ok(l+"Quanto custa: "+s,v in g.inner_text('.wz-t'),g.inner_text('.wz-t')); g.click('[data-w="-1"]'); g.wait_for_timeout(200)
        ok(l+"sem erro de JS",not er,er); c.close()
    b.close()
print("FALHAS:",bad)
