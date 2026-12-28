import re,os,json,sys
from collections import defaultdict
from playwright.sync_api import sync_playwright
R='/home/claude/work/repo/';B='http://localhost:8765/'
S=["index","solutions","website-design","seo-geo-local-visibility","crm-sales-management","ai-agents-automation","custom-software","projects","projects/felicita","projects/beatriz-galdino","projects/dr-alvaro-cabral","about","contact","thanks","legal","terms","contracting","payments","changes","refunds","privacy","cookies","intellectual-property","ai-use","legal-notice"]
P=[l+s+'.html' for l in('','en/','es/') for s in S]+['404.html']
# estático: links, títulos, h1, schema
T=defaultdict(list);D=defaultdict(list);bad=[]
for f in P:
    t=open(R+f).read();T[re.search('<title>(.*?)</title>',t)[1]].append(f);d=re.search('name="description" content="(.*?)"',t)[1];D[d].append(f)
    if len(d)>165: bad.append((f,'desc',len(d)))
    if t.count('<h1')!=1: bad.append((f,'h1'))
    json.loads(re.search(r'ld\+json">(.*?)</script>',t)[1])
    for h in re.findall(r'(?:href|src|data-d|data-m|data-ok)="(/[^"]*)"',t):
        q=h.split('?')[0].split('#')[0]; x=R+q.lstrip('/')+('index.html' if q.endswith('/') else '')
        if not os.path.exists(x): bad.append((f,h))
    for w in ['agência','estúdio digital','Madrid','Laborat','Bizum','—','mundo inteiro']:
        b=re.sub(r'<script.*?</script>','',t[t.find('<body'):],flags=re.S)
        if w in b: bad.append((f,'termo',w))
print('titulos repetidos',[v for v in T.values() if len(v)>1],'desc repetidas',[v for v in D.values() if len(v)>1]);print('problemas',bad[:20],len(bad))
axe=open('/home/claude/work/esb/node_modules/axe-core/axe.min.js').read();V=defaultdict(set);ov=[];errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in (320,360,390,430,768,1024,1280,1920):
        c=b.new_context(viewport={'width':w,'height':800},reduced_motion='reduce',is_mobile=w<800,has_touch=w<800);g=c.new_page();g.on('pageerror',lambda e:errs.append(str(e)))
        for f in P:
            g.goto(B+f,wait_until='load')
            r=g.evaluate("()=>{const W=innerWidth,o=document.documentElement.scrollWidth;const v=[];document.querySelectorAll('main *,footer *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+2&&!e.closest('.tabs,.crm,.tw,.scene,.orb,.pd,.hero-s,.gs,.mp,.pt')&&getComputedStyle(e).visibility!='hidden')v.push(e.className||e.tagName)});return [o>W+1?o:0,v.slice(0,3)]}")
            if r[0] or r[1]: ov.append((w,f,r))
            if w in(390,1280):
                g.evaluate(axe);a=g.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.slice(0,2).map(n=>n.target.join(' ')+' | '+(n.any[0]?n.any[0].message:'')).join(' ;; ')]))")
                for x in a: V[(x[0],x[1],x[2][:260])].add(f"{w}:{f}")
        c.close()
    b.close()
print('estouro',len(ov),ov[:8]);print('erros js',set(errs))
for k,v in V.items(): print(k,len(v),sorted(v)[:2])
