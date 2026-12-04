# Reel 2026-12-04: unicorns "Look inside" (Liora, Amira, Fiora, Elina)
# Inputs in S: pages rendered at 300 dpi p-<page>.png, full cover wrap at 150 dpi coverhi-1.png
import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; OUT="/home/claude/mibblora-media/reels/reel8_unicorns_look_inside.mp4"
PREVIEW=len(sys.argv)>2
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def coloring(fn):
    im=Image.open(S+fn).convert("RGB"); a=np.asarray(im).min(2)
    ys,xs=np.where(a<200); pad=30
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),xs.max()+pad,ys.max()+pad))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,paper=False,b=16):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),(255,255,255) if paper else CREAM); bg.paste(im,(b,b)); return bg
cov=Image.open(S+"coverhi-1.png").convert("RGB"); cw,ch=cov.size
front=cov.crop((int(cw*0.508),int(ch*0.012),int(cw*0.99),int(ch*0.988)))
friends=cov.crop((int(cw*0.045),int(ch*0.43),int(cw*0.46),int(ch*0.685)))
story=Image.open(S+"p-04.png").convert("RGB"); story=story.crop((150,130,story.width-150,1500))
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=90); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(52,58,118)),bg,glow)
random.seed(1204)
spark=[(random.uniform(0,W),random.uniform(0,H),random.uniform(2,5),random.uniform(0,6.28),random.choice([(255,255,255),GOLD])) for _ in range(80)]
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
slides=[("hook",fit(front,940,1060),["Peek inside this","unicorn book"],2.8),
        ("img",framed(fit(friends,1000,600)),["4 unicorn friends"],2.4),
        ("img",framed(fit(story,940,900),paper=True),["Read a story together"],2.3),
        ("img",framed(fit(coloring("p-10.png"),860,1080),paper=True),["Then color Liora's rainbow"],2.3),
        ("img",framed(fit(coloring("p-54.png"),860,1080),paper=True),["40 big coloring pages"],2.2),
        ("img",framed(fit(coloring("p-84.png"),860,1080),paper=True),["Simple lines for ages 3-6"],2.2),
        ("end",fit(front,820,1040),None,3.3)]
def render(k,img,card,t,dur):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.05*(t/dur)
    im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
    if k=="hook":
        fr.paste(im,((W-im.width)//2,1180-im.height//2)); txt(d,card,240,96)
    elif k=="img":
        fr.paste(im,((W-im.width)//2,1110-im.height//2)); txt(d,card,250,84)
    else:
        y0=250; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+50; y=txt(d,["Which unicorn will they love?"],y,62); txt(d,["Link in bio"],y+10,56,CREAM,SANS)
    return fr
def sparkle(fr,gt):
    d=ImageDraw.Draw(fr)
    for x,y,r,ph,c in spark:
        a=0.5+0.5*math.sin(gt*2.2+ph); rr=r*(0.4+0.8*a); yy=(y-12*gt)%H
        d.ellipse((x-rr,yy-rr,x+rr,yy+rr),fill=c)
    return fr
if PREVIEW:
    for i,(k,img,card,dur) in enumerate(slides): sparkle(render(k,img,card,1,dur),1).save(S+f"prev_{i}.jpg")
    sys.exit()
total=sum(s[3] for s in slides)
subprocess.run(["python3","/home/claude/mibblora-media/tools/2026-12-04/music.py",str(total)],check=True,cwd=S)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",S+"music.wav",
 "-c:v","libx264","-profile:v","main","-level","4.0","-preset","medium","-crf","19","-bf","0","-g","30","-pix_fmt","yuv420p",
 "-c:a","aac","-b:a","128k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
XF=0.3; gt=0.0; prev=None
for i,(k,img,card,dur) in enumerate(slides):
    for n in range(int(round(dur*FPS))):
        t=n/FPS; fr=render(k,img,card,t,dur)
        if prev is not None and t<XF: fr=Image.blend(prev,fr,t/XF)
        proc.stdin.write(sparkle(fr,gt).tobytes()); gt+=1/FPS
    prev=render(k,img,card,dur,dur)
proc.stdin.close(); proc.wait(); print("done",total)
