"""Todo preço escrito no site e no assistente precisa existir na fonte única. Uso: python3 test_prices.py PASTA_PREVIA"""
import re,sys,glob,html,json,offers as O,presence as P
D=sys.argv[1].rstrip('/')+'/'; br,eu=set(),set()
def add(v):
    if v: br.add(v[0]); eu.add(v[1])
for o in [*O.OF.values(),*P.PG.values()]:
    for x in o["plans"]+o.get("fmts",[])+o["bases"]+[a for _,l in o["groups"] for a in l]:
        add(x.get("b")); add(x.get("m")); add(x.get("b2")); [add(v) for v in (x.get("bb") or {}).values()]
        for a,b in re.findall(r"\{([\d.]+)\|([\d.]+)\}",str(x.get("y") or "")): br.add(int(a.replace(".",""))); eu.add(int(b.replace(".","")))
for c in P.COMBO: add(c)
br|={500,40}  # crédito do Essencial e domínio .com.br por ano
for b in P.DL.BD["p"]:
    for z,c in enumerate((br,eu)): t=sum(P.price(*k)[z] for _,k in b["i"]); p=b["price"][z]; assert t>p,(b["id"],t); c|={t,p,t-p}; print(b["id"],t,"->",p,"economia",t-p)
n=lambda s:int(s.replace(".","")); bad=[]
FIC=re.compile(r'<div class="(?:demo|pd|shot)[ "].*?</section>',re.S)
def chk(f,t):
    for m in re.finditer(r"R\$[\s\u00a0]?(\d[\d.]*)",t):
        if n(m[1].rstrip("."))not in br: bad.append((f,m[0],t[max(0,m.start()-50):m.end()+15]))
    for m in re.finditer(r"(\d[\d.]*)[\s\u00a0]?€",t):
        if n(m[1])not in eu: bad.append((f,m[0],t[max(0,m.start()-50):m.end()+10]))
k=0
for f in glob.glob(D+"**/*.html",recursive=True):
    if "/demo/" in f or "contact" in f: continue
    t=open(f,encoding="utf-8").read(); t=FIC.sub("</section>",t); t=re.sub(r"<script(?! type=\"application/ld).*?</script>|<style.*?</style>","",t,flags=re.S); t=html.unescape(re.sub(r'data-(?:br|pt)="([^"]*)"[^>]*>',r"> \1 ",t)); chk(f[len(D):],re.sub(r"<[^>]+>"," ",t)); k+=1
    for a in re.findall(r'"minPrice":(\d+),"priceCurrency":"(BRL|EUR)"',t):
        if int(a[0]) not in (br if a[1]=="BRL" else eu): bad.append((f,a))
chk("assistente-base.txt",open("assistente-base.txt",encoding="utf-8").read())
b=open("assistente-base.txt",encoding="utf-8").read(); falta=[(p["id"],p["b"] or p["m"]) for o in P.PG.values() for p in o["plans"] if "R$ "+f"{(p['b'] or p['m'])[0]:,}".replace(",",".") not in b]
print(k,"páginas; preços fora da fonte única:",len(bad)); [print("  ",x) for x in bad[:15]]; print("níveis que o assistente não conhece:",falta)
