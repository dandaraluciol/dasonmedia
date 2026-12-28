import sys,time
from make_case_records import *
import film
K={"d":(1120,700,2,False),"t":(1000,625,1.72,False),"m":(390,844,2,True)}
def st(n,k):
    w,h,d,m=K[k]; b=n.split("-")[0]; U={"bia":"http://localhost:8771/","alvaro":"http://localhost:8772/","felicita":"http://localhost:8766/"}[b]
    f=F(U,w,h,d,None,css={"bia":BIA,"alvaro":ALV,"felicita":FEL}[b],mob=m)
    if n=="bia-abertura":
        for _ in range(12): f.g.clock.run_for(50); time.sleep(.4)
        f.skip(3)
    elif n=="bia-fases": pre(f); f.y(f.top(".cab",84)); f.skip(1.6)
    elif n=="bia-cuidado": pre(f); f.y(f.top(".topo-v",300 if not m else 90)); f.skip(1); f.y(f.top(".cont-v",10 if not m else -60)); f.skip(2.5)
    elif n=="felicita-tratamentos": pre(f); f.g.evaluate("()=>document.querySelectorAll('#tratamentos *').forEach(e=>{if(!e.children.length&&/R\\$/.test(e.textContent))e.style.visibility='hidden'})"); f.y(f.top("#tratamentos",70)); f.skip(2)
    elif n=="alvaro-abertura": pronto(f); f.skip(3)
    elif n=="alvaro-agulha":
        pronto(f); pre(f); t=f.top("[data-narra]",0); H=f.g.evaluate("document.querySelector('[data-narra]').offsetHeight"); f.y(t+(H-h)*.5); f.skip(3)
    f.g.screenshot(path=f"foto/{n}-{k}.png",timeout=180000); print(n,k,flush=True); f.end()
import os; os.makedirs("foto",exist_ok=True)
if __name__=="__main__":
    for a in sys.argv[1:]: st(*a.split(":"))
