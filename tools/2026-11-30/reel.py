# Reel 2026-11-30: Little Dino Coloring Journey, look inside
import subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/d/"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def coloring(p):
    im=Image.open(f"{S}p{p}-{p:02d}.png").convert("RGB")
    im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.97)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); pad=20
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),min(xs.max()+pad,im.width),min(ys.max()+pad,im.height)))
def fact():
    im=Image.open(S+"p4-04.png").convert("RGB"); return im.crop((int(im.width*0.06),int(im.height*0.09),int(im.width*0.94),int(im.height*0.42)))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=(255,255,255),b=18):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
cov=Image.open(S+"cover-1.png").convert("RGB")
front=cov.crop((int(cov.width*0.512),int(cov.height*0.012),int(cov.width*0.988),int(cov.height*0.988)))
front.save("/tmp/w/cover_front.png")
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=90); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,glow)
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
slides=[("color",19,["Got a little","dino fan?"],2.7),
        ("color",23,["Meet T. rex"],2.1),
        ("color",39,["Meet Triceratops"],2.1),
        ("color",59,["Meet Stegosaurus"],2.1),
        ("color",85,["Meet Ankylosaurus"],2.1),
        ("fact",None,["Fun dino facts too"],2.3),
        ("end",None,None,3.6)]
prep=[]
for k,src,card,dur in slides:
    if k=="color": img=framed(fit(coloring(src),860,1150))
    elif k=="fact": img=framed(fit(fact(),940,1000))
    else: img=fit(front,840,1110)
    prep.append((k,img,card,dur))
def render(k,img,card,t,dur):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.05*(t/dur)
    im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
    if k=="end":
        y0=215; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+45; y=txt(d,["For little dino fans 3-6"],y,62); txt(d,["Link in bio"],y+10,56,CREAM,SANS)
    else:
        fr.paste(im,((W-im.width)//2,1090-im.height//2))
        if card: txt(d,card,215 if len(card)==1 else 175,96)
    return fr
total=sum(s[3] for s in slides); print("dur",total)
subprocess.run(["python3","/home/claude/mibblora-media/tools/2026-11-30/music.py",str(total)],check=True)
out="/home/claude/mibblora-media/reels/reel6_little_dino_look_inside.mp4"
p=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/w/music.wav",
 "-c:v","libx264","-profile:v","main","-level","4.0","-preset","medium","-crf","19","-bf","0","-g","30","-r","30","-pix_fmt","yuv420p",
 "-c:a","aac","-b:a","128k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
prev=None; XF=0.3
for i,(k,img,card,dur) in enumerate(prep):
    for n in range(int(round(dur*FPS))):
        t=n/FPS; fr=render(k,img,card,t,dur)
        if prev is not None and t<XF: fr=Image.blend(prev,fr,t/XF)
        p.stdin.write(fr.tobytes())
        if i==0 and n==30: fr.save("/tmp/w/frame_hook.jpg",quality=90)
        if k=="end" and n==60: fr.save("/tmp/w/frame_end.jpg",quality=90)
        if k=="fact" and n==40: fr.save("/tmp/w/frame_fact.jpg",quality=90)
        if i==2 and n==40: fr.save("/tmp/w/frame_color.jpg",quality=90)
    prev=render(k,img,card,dur,dur)
p.stdin.close(); p.wait(); print("ok",p.returncode)
