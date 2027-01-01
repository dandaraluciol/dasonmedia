"""Auditoria do site gerado. Uso: python3 test_site.py URL_PREVIA/ PASTA_CLOUDFLARE [axe.min.js]
   SEO, links, âncoras, dados estruturados, idiomas, transbordo, toque, acessibilidade, botões e erros de JavaScript."""
import sys,re,os,json,glob,html
from collections import defaultdict
from playwright.sync_api import sync_playwright
B,D=sys.argv[1],sys.argv[2].rstrip('/')+'/'; AX=open(sys.argv[3]).read() if len(sys.argv)>3 else ""
bad=[]; P=[os.path.relpath(f,D) for f in glob.glob(D+'**/*.html',recursive=True) if '/demo/' not in f]
T=defaultdict(list); DS=defaultdict(list); ids={}
for f in P: ids[f]=set(re.findall(r'\bid="([^"]+)"',open(D+f,encoding='utf-8').read()))
def res(h):
    h=h.split('?')[0].split('#')[0].lstrip('/'); 
    for x in (h,h+'.html',(h+'/index.html').lstrip('/'),h+'index.html'):
        if x and os.path.isfile(D+x): return x
for f in P:
    t=open(D+f,encoding='utf-8').read(); ttl=html.unescape(re.search('<title>(.*?)</title>',t)[1]); de=html.unescape(re.search('name="description" content="(.*?)"',t)[1]); T[ttl].append(f); DS[de].append(f)
    if len(ttl)>70: bad.append((f,'título longo',len(ttl)))
    if not 70<=len(de)<=165 and 'noindex' not in t: bad.append((f,'descrição',len(de)))
    if t.count('<h1')!=1: bad.append((f,'h1',t.count('<h1')))
    hs=[int(x) for x in re.findall(r'<h([1-6])[ >]',t)]
    if any(b-a>1 for a,b in zip(hs,hs[1:])): bad.append((f,'salto de título'))
    if 'noindex' not in t:
        if 'rel="canonical"' not in t or t.count('hreflang=')<4: bad.append((f,'canonical/hreflang'))
    for x in re.findall(r'ld\+json">(.*?)</script>',t,re.S): json.loads(x)
    for m in re.findall(r'<img[^>]*>',t):
        if ' alt=' not in m: bad.append((f,'img sem alt',m[:80]))
        if 'width=' not in m: bad.append((f,'img sem tamanho',m[:80]))
    for a,h in re.findall(r'\b(href|src|poster|data-src|data-ok)="([^"]*)"',t):
        if h.startswith(('http','mailto:','data:')): continue
        if h.startswith('#'):
            if h!='#main' and h[1:] not in ids[f]: bad.append((f,'âncora',h))
            continue
        r=res(h)
        if not r and h!='/' : bad.append((f,'link',h)); continue
        if '#' in h and r in ids and '/demo/' not in h and h.split('#')[1] not in ids[r]: bad.append((f,'âncora',h))
    for s in re.findall(r'srcset="([^"]*)"',t):
        for x in s.split(','):
            x=x.split()[0] if x.strip() else ''
            if x.startswith('/') and not os.path.isfile(D+x.lstrip('/')): bad.append((f,'srcset',x))
    v=html.unescape(re.sub(r'<script.*?</script>|<[^>]+>',' ',t[t.index('<body'):],flags=re.S))
    for w in ('agência','estúdio digital','Madrid','Bizum','—','undefined','None'):
        if re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',v): bad.append((f,'termo',w))
    if re.search(r'(?i)\b18 ?x\b|\b18 (vezes|instal|cuotas|plazos|parcelas)|(três|three|tres) (clientes|clients|identidades|identities|negócios|businesses|negocios)',v+t): bad.append((f,'parcelamento ou contagem de projetos'))
bad+=[('título repetido',v) for v in T.values() if len(v)>1]+[('descrição repetida',v) for v in DS.values() if len(v)>1]
sm=open(D+'sitemap.xml').read(); 
for u in re.findall(r'<loc>https://dasontech.dev(.*?)</loc>',sm):
    if u!='/' and not res(u): bad.append(('sitemap',u))
print(len(P),'páginas,',sm.count('<loc>'),'no sitemap; problemas:',len(bad)); [print('  ',x) for x in bad[:25]]
S=[f for f in P if f!='404.html']; V=defaultdict(set); er=set(); ov=[]; tp=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in (320,390,768,1024,1366,1920):
        c=b.new_context(viewport={'width':w,'height':850},reduced_motion='reduce',is_mobile=w<800,has_touch=w<800); g=c.new_page(); g.on('pageerror',lambda e:er.add((g.url,str(e)))); g.on('console',lambda m:er.add((g.url,m.text[:120])) if m.type=='error' and 'accounts.google' not in m.text and 'ERR_' not in m.text else None)
        for f in S:
            if w in (320,768,1920) and any(k in f for k in ('legal','terms','privacy','refunds','changes','contracting','payments','intellectual','ai-use')): continue
            g.goto(B+f,wait_until='domcontentloaded'); g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            r=g.evaluate("()=>{const W=innerWidth,v=[];document.querySelectorAll('main *,footer *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+2&&r.left<W&&!e.closest('.orn,.xbd,.tabs,.crm,.tw,.pd,.demo,.hr-v,.csh,.ty-i,.fin,.c-bar,.ch-s,.lv,.shot,.cmp,.wz-n')&&getComputedStyle(e).visibility!='hidden')v.push(e.className||e.tagName)});return [document.documentElement.scrollWidth>W+1,v.slice(0,3)]}")
            if r[0] or r[1]: ov.append((w,f,r))
            if w==390 and not f.startswith(('en/','es/')):
                q=g.evaluate("()=>[...document.querySelectorAll('main a,main button,main input,main select,main summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.height<24||r.width<24)&&!e.closest('p,li p,dd,.vh,.hp')&&!e.classList.contains('tm')&&e.type!='checkbox'&&e.type!='radio'}).map(e=>e.className+':'+e.textContent.slice(0,20)).slice(0,3)")
                if q: tp.append((f,q))
            if AX and w in (390,1366) and not f.startswith('es/'):
                g.evaluate(AX)
                for x in g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.slice(0,2).map(n=>n.target.join(' ')+' | '+(n.any[0]?n.any[0].message:'')).join(' ;; ')]))"): V[(x[0],x[1],x[2][:240])].add(f"{w}:{f}")
        c.close()
    b.close()
print('transbordo:',len(ov),ov[:6]); print('toque pequeno:',tp[:6]); print('erros JS:',list(er)[:5]); print('acessibilidade:',len(V)); [print('  ',k,len(v),sorted(v)[:2]) for k,v in V.items()]
