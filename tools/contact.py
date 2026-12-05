#!/opt/venv/bin/python
"""mp4 からキーフレームを取り出してコンタクトシート(PNG)を作る。
  contact.py video.mp4 out.png [--n 12] [--times 1,5,9] [--cols 3] [--width 640]
"""
import argparse, subprocess, tempfile, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def dur(v):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",v]).decode())

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--n", type=int, default=12); ap.add_argument("--times", default="")
ap.add_argument("--cols", type=int, default=3); ap.add_argument("--width", type=int, default=640)
a = ap.parse_args()
d = dur(a.video)
ts = [float(x) for x in a.times.split(",")] if a.times else [d*(i+0.5)/a.n for i in range(a.n)]
tmp = Path(tempfile.mkdtemp())
ims = []
for i, t in enumerate(ts):
    f = tmp/f"{i}.png"
    subprocess.check_call(["ffmpeg","-y","-v","error","-ss",f"{min(t,d-0.05):.3f}","-i",a.video,"-frames:v","1",str(f)])
    im = Image.open(f).convert("RGB"); h = int(a.width*im.height/im.width); im = im.resize((a.width,h))
    dr = ImageDraw.Draw(im); dr.rectangle((0,0,92,22),fill=(0,0,0)); dr.text((4,4),f"{t:6.1f}s",fill=(255,255,0))
    ims.append(im)
cols = a.cols; rows = (len(ims)+cols-1)//cols
W = a.width; H = ims[0].height
sheet = Image.new("RGB",(cols*W+(cols+1)*4, rows*H+(rows+1)*4),(40,40,40))
for i, im in enumerate(ims):
    sheet.paste(im,(4+(i%cols)*(W+4), 4+(i//cols)*(H+4)))
sheet.save(a.out)
print(a.out, sheet.size)
