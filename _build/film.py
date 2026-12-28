"""Grava um site real quadro a quadro: relógio controlado, sem alterar os arquivos do cliente."""
import subprocess,time
from playwright.sync_api import sync_playwright
A=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
STEP="""dt=>{for(const a of document.getAnimations()){try{const t=a.effect&&a.effect.getComputedTiming();a.pause();const n=(a.currentTime||0)+dt;if(t&&isFinite(t.endTime)&&n>=t.endTime)a.finish();else a.currentTime=n}catch(e){}}}"""
class Film:
    def __init__(s,url,w,h,dsf,out,fps=30,css="",mob=False,warm=0,hidecur=True):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path="/usr/bin/google-chrome",args=A)
        s.c=s.b.new_context(viewport={"width":w,"height":h},device_scale_factor=dsf,is_mobile=mob,has_touch=mob,locale="pt-BR")
        s.g=s.c.new_page(); s.w,s.h=w,h; s.fps=fps; s.dt=1000/fps; s.n=0; s.acc=0.0; s.t0=time.time()
        s.g.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url or r.request.url.startswith(("data:","blob:")) else r.abort())
        s.g.add_init_script("window.FORCA3D=1"); s.g.clock.install(time=1000); s.g.goto(url,wait_until="load"); s.g.clock.pause_at(60000)
        if css: s.g.add_style_tag(content=css)
        W,H=int(w*dsf)//2*2,int(h*dsf)//2*2
        s.ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-r",str(fps),"-i","-","-vf",f"crop={W}:{H}:0:0","-c:v","libx264","-crf","12","-preset","veryfast","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE) if out else None
        s.skip(warm)
    def tick(s):
        s.acc+=s.dt; k=int(s.acc); s.acc-=k; s.g.clock.run_for(k); s.g.evaluate(STEP,s.dt)
    def skip(s,sec):
        for _ in range(int(sec*s.fps)): s.tick()
    def shot(s): 
        d=s.g.screenshot(type="jpeg",quality=93,timeout=180000)
        if s.ff: s.ff.stdin.write(d)
        s.n+=1; return d
    def roll(s,sec,f=None,ease=True):
        N=max(1,int(sec*s.fps))
        for i in range(1,N+1):
            u=i/N; e=u*u*(3-2*u) if ease else u
            if f: f(e)
            s.tick(); s.shot()
    def y(s,v): s.g.evaluate("v=>scrollTo({top:v,behavior:'instant'})",v)
    def top(s,sel,off=0): return s.g.evaluate("([q,o])=>document.querySelector(q).getBoundingClientRect().top+scrollY-o",[sel,off])
    def end(s):
        if s.ff: s.ff.stdin.close(); s.ff.wait()
        print("quadros",s.n,"seg",round(time.time()-s.t0)); s.b.close(); s.p.stop()
