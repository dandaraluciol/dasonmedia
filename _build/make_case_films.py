#!/usr/bin/env python3
"""Telas e vídeos dos cases com filme, gravados dos próprios sites (nada é montado nem ampliado).
   Recebe a pasta com as gravações brutas (nome-d.mp4 a 1600x1000, nome-m.mp4 a 780x1688) e as fotos (nome-d.png, -t.png, -m.png).
   Ficam ocultos na captura: registro profissional, cidade, endereço, telefone e preços.
   python3 _build/make_case_films.py videos PASTA | fotos PASTA
   Trocou um vídeo? Suba VID_V em build.py e V aqui. Trocou uma foto? Suba V de make_case_shots.py e SHOT_V."""
import os, sys, glob, subprocess
from PIL import Image
V = "v1"; S = "v3"; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "cases")
W = {"d":(640,800,960,1280,1600,2240),"t":(640,960,1280,1720),"m":(180,240,320,480)}
mode, src = sys.argv[1:3]; only = sys.argv[3:]
if mode == "videos":
    for f in sorted(glob.glob(src+"/*.mp4")):
        n = os.path.basename(f)[:-4]; k = n[-1]
        if only and n not in only: continue
        w = 1280 if k == "d" else 540; o = f"{OUT}/{n}-{V}"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f,"-an","-vf",f"scale={w}:-2:flags=lanczos","-c:v","libx264","-preset","slow","-crf","25" if k=="d" else "26","-maxrate","1500k" if k=="d" else "900k","-bufsize","3000k","-pix_fmt","yuv420p","-movflags","+faststart",o+".mp4"],check=True)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-ss","2.0","-i",f,"-frames:v","1","-vf",f"scale={w}:-2:flags=lanczos",src+"/_p.png"],check=True)
        Image.open(src+"/_p.png").convert("RGB").save(o+".webp",quality=84,method=6); print(n, os.path.getsize(o+".mp4")//1024, "KB")
else:
    for f in sorted(glob.glob(src+"/*-[dtm].png")):
        n = os.path.basename(f)[:-4]; im = Image.open(f).convert("RGB")
        for w in W[n[-1]]: (im if w == im.width else im.resize((w, round(w*im.height/im.width)), Image.LANCZOS)).save(f"{OUT}/{n}-{S}-{w}.webp",quality=88,method=6,use_sharp_yuv=True)
        print(n, im.size)
