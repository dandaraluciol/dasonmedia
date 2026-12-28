import sys,time,math
from film import *
CUR="#cx{position:fixed;z-index:2147483647;left:0;top:0;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:rgba(255,255,255,.9);border:1px solid rgba(20,20,20,.35);box-shadow:0 6px 18px rgba(0,0,0,.35);pointer-events:none;opacity:0}"
BIA=CUR+".nq,.no small{visibility:hidden!important}"          # registro profissional
ALV=CUR+".ident span:last-child,.onde{display:none!important}"  # registro e cidades
FEL=CUR+"#invite,#feliBtn,#waFab,#progress,#mbar,.mbar{display:none!important}"
class F(Film):
    def cur(s,x,y,o=1,k=1):
        s.g.evaluate("([x,y,o,k])=>{let c=document.getElementById('cx');if(!c){c=document.createElement('div');c.id='cx';document.documentElement.append(c)}c.style.opacity=o;c.style.transform=`translate(${x}px,${y}px) scale(${k})`}",[x,y,o,k]); s.mx,s.my=x,y
    def go(s,x,y,sec,show=True):
        x0,y0=getattr(s,"mx",s.w*.6),getattr(s,"my",s.h*.7)
        def f(e):
            a,b=x0+(x-x0)*e,y0+(y-y0)*e; s.g.mouse.move(a,b)
            if show: s.cur(a,b)
            else: s.mx,s.my=a,b
        s.roll(sec,f)
    def mid(s,sel,n=0): 
        r=s.g.evaluate("([q,n])=>{const r=document.querySelectorAll(q)[n].getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}",[sel,n]); return r
    def tap(s,sel,n=0,sec=.5):
        x,y=s.mid(sel,n); s.go(x,y,sec); s.cur(x,y,1,.7); s.g.evaluate("([q,n])=>document.querySelectorAll(q)[n].click()",[sel,n]); s.roll(.12); s.cur(x,y,1,1)
    def scroll(s,a,b,sec,ease=True): s.roll(sec,lambda e:s.y(a+(b-a)*e),ease)
def mk(n,m):
    b,site=(n.split("-")[0],n.split("-")[0]); U={"bia":"http://localhost:8771/","alv":"http://localhost:8772/","fel":"http://localhost:8766/"}[b]; C={"bia":BIA,"alv":ALV,"fel":FEL}[b]
    w,h,d=(390,844,2) if m else (1280,800,1.25 if n not in("bia-abertura",) else 1.25)
    return F(U,w,h,d,f"clip/{n}-{'m' if m else 'd'}.mp4",css=C,mob=m)
def pre(f):  # carrega as imagens preguiçosas e volta ao topo
    H=f.g.evaluate("document.documentElement.scrollHeight")
    for y in range(0,H,600): f.y(y); f.g.clock.run_for(60); time.sleep(.05)
    time.sleep(1.2)
def bia_abertura(f,m):
    for _ in range(12): f.g.clock.run_for(50); time.sleep(.4)
    f.skip(1.6 if not m else 1.4)
    if m: f.roll(1.6); f.scroll(0,150,1.6); f.roll(1.2)
    else: 
        f.mx,f.my=640,400
        f.go(980,300,1.7,False); f.go(330,520,2.0,False); f.go(700,420,1.3,False)
def bia_prato(f,m):
    pre(f); t=f.top(".juntas",0); f.y(t-f.h*.9); f.skip(.4); f.scroll(t-f.h*.8,f.top(".mesa-j",120) if m else t+70,2.0)
    f.roll(.3)
    if m: f.roll(1.8)
    else:
        for i in (1,2,0): f.tap(".juntas li button",i,.45); f.roll(.45)
def bia_fases(f,m):
    pre(f); t=f.top("#fases",0); f.y(t-300); f.skip(.3); f.scroll(t-300,f.top(".nomes",70 if not m else 90),1.2); f.roll(.2)
    for i in ((2,3,1) if not m else (1,2,3)): 
        if m: f.g.evaluate("i=>document.querySelectorAll('.nomes button')[i].click()",i); f.roll(1.25)
        else: f.tap(".nomes button",i,.4); f.roll(.85)
def bia_ramo(f,m):
    pre(f); t=f.top(".ramo",0); f.y(t-f.h); f.skip(.4); H=f.g.evaluate("document.querySelector('.ramo').offsetHeight"); f.scroll(t-f.h*.75,t+H-f.h*.85,5.0); f.roll(.4)
def bia_mensagem(f,m):
    pre(f); q=".papo" if m else ".reserva"; f.y(f.top(q,300 if m else 150)); f.skip(1.4); f.roll(.4)
    for s,i in ((".reserva input[name=fase]",2),(".reserva input[name=formato]",1)):
        if m: f.g.evaluate("([q,i])=>document.querySelectorAll(q)[i].click()",[s,i]); f.roll(1.2)
        else:
            x,y=f.mid(s+"+span",i); f.go(x,y,.5); f.g.evaluate("([q,i])=>document.querySelectorAll(q)[i].click()",[s,i]); f.roll(.8)
    if not m:
        f.g.evaluate("document.querySelector('#nome').focus({preventScroll:true})")
        for c in "Marina": f.g.keyboard.type(c); f.roll(.13)
    f.roll(1.0)
def pronto(f):
    for _ in range(60):
        f.g.clock.run_for(100); time.sleep(.5)
        if f.g.evaluate("()=>!!(window.__site&&window.__site.corpo)"): break
    print("3d",f.g.evaluate("()=>!!(window.__site&&window.__site.corpo)"),flush=True); f.skip(.5)
def alv_abertura(f,m):
    pronto(f); f.g.evaluate("()=>window.__site.corpo.emergir(true)"); f.roll(5.2)
def alv_caminho(f,m):
    pronto(f); pre(f); f.y(0); f.skip(.5); t=f.top("[data-narra]",0); H=f.g.evaluate("document.querySelector('[data-narra]').offsetHeight"); f.y(t); f.skip(1.5); f.scroll(t,t+H-f.h,10.5,False); f.roll(.6)
def alv_atlas(f,m):
    pronto(f); pre(f); f.y(f.top("#s-atlas",0)); f.skip(3); f.roll(.4)
    for r in ("cervical","ombros","lombar"):
        if m: f.g.evaluate("r=>document.querySelector(`#s-atlas [data-reg=${r}]`).click()",r); f.roll(1.7)
        else: f.tap(f"#s-atlas [data-reg={r}]",0,.45); f.roll(1.35)
def alv_tecnicas(f,m):
    pronto(f); pre(f); f.y(f.top("#s-ciencia",0)); f.skip(3); f.roll(.5)
    for i in (1,2,3):
        if m: f.g.evaluate("i=>document.querySelectorAll('.tec-b')[i].click()",i); f.roll(1.3)
        else: f.tap(".tec-b",i,.4); f.roll(1)
def fel_pre(f,m):
    pre(f); f.y(f.top("#stage",90)); 
    for _ in range(14): f.g.clock.run_for(60); time.sleep(.35)
    f.skip(1.5); f.roll(.3)
def fel_corpo(f,m):
    fel_pre(f,m); x,y=f.mid("#stage"); f.mx,f.my=x,y
    if m: f.go(x-60,y,.1,False); f.g.mouse.down(); f.go(x+95,y,1.9,False); f.go(x-40,y,1.7,False); f.g.mouse.up(); f.roll(.5)
    else: f.go(x-90,y,.4); f.g.mouse.down(); f.go(x+130,y,1.9); f.go(x-60,y,1.7); f.g.mouse.up(); f.roll(.6)
def fel_beneficios(f,m):
    fel_pre(f,m)
    for c in ("mobilidade","flexibilidade","equilibrio"):
        if m: f.g.evaluate("c=>document.querySelector(`.cat[data-c=${c}]`).click()",c); f.roll(1.6)
        else: f.tap(f".cat[data-c={c}]",0,.45); f.roll(1.4)
if __name__=="__main__":
    for a in sys.argv[1:]:
        n,k=a.rsplit(":",1); f=mk(n,k=="m"); print(a,flush=True)
        try: globals()[n.replace("-","_")](f,k=="m")
        except Exception as e: print("FALHA",a,repr(e)[:300],flush=True)
        f.end()
