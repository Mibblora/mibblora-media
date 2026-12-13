# Reel 2026-12-13: unicorns, Third Sunday of Advent before/after (page 76 colored digitally, see segment.py/arcs.py/color_page.py)
import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/u/"; OUT="/home/claude/mibblora-media/reels/reel13_unicorns_advent3_before_after.mp4"
PREVIEW=len(sys.argv)>1
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def coloring(p):
    im=Image.open(f"{S}hp-{p}.png").convert("RGB")
    im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.97)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); pad=20
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),min(xs.max()+pad,im.width),min(ys.max()+pad,im.height)))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=(255,255,255),b=16):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
cov=Image.open(S+"coverhi-1.png").convert("RGB"); cw,ch=cov.size
front=cov.crop((int(cw*0.508),int(ch*0.012),int(cw*0.99),int(ch*0.988)))
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=90); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(52,58,118)),bg,glow)
random.seed(1213)
spark=[(random.uniform(0,W),random.uniform(0,H),random.uniform(2,5),random.uniform(0,6.28),random.choice([(255,255,255),GOLD])) for _ in range(70)]
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
BH=1180
raw=Image.open(S+"hp-76.png").convert("RGB").crop((480,285,2070,3015))
before=fit(raw,2000,BH); after=fit(Image.open(S+"p76_colored.png").convert("RGB"),2000,BH)
BW=before.width
slides=[("ba",None,["Plain lines to","rainbow magic"],5.0),
        ("color",Image.open(S+"p76_colored.png").convert("RGB"),["A cozy Advent","Sunday idea"],2.4),
        ("color",coloring(72),["40 pages","to color"],2.2),
        ("color",coloring(66),["4 sweet unicorn","stories"],2.2),
        ("color",coloring(82),["Simple lines","for ages 3-6"],2.2),
        ("end",None,None,3.4)]
prep=[]
for k,src,card,dur in slides:
    if k=="color": img=framed(fit(src,900,1150))
    elif k=="end": img=fit(front,820,1040)
    else: img=None
    prep.append((k,img,card,dur))
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def render(k,img,card,t,dur):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.05*(t/dur)
    if k=="ba":
        p=ease((t-1.5)/1.8); cut=int(BW*p)
        im=before.copy()
        if cut>0: im.paste(after.crop((0,0,cut,BH)),(0,0))
        im=framed(im)
        x0=(W-im.width)//2; y0=1130-im.height//2; fr.paste(im,(x0,y0))
        if 0<cut<BW: d.rectangle((x0+16+cut-3,y0+16,x0+16+cut+3,y0+16+BH),fill=GOLD)
        lab="BEFORE" if p<0.5 else "AFTER"
        f=font(SANS,40); w=d.textlength(lab,font=f)
        d.rounded_rectangle(((W-w)/2-24,y0+BH-60,(W+w)/2+24,y0+BH+4),18,fill=NAVY); d.text(((W-w)/2,y0+BH-54),lab,font=f,fill=CREAM)
        txt(d,card,250,92)
    elif k=="color":
        im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR); fr.paste(im,((W-im.width)//2,1100-im.height//2))
        txt(d,card,250,92)
    else:
        im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
        y0=250; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+50; y=txt(d,["Their rainbow is waiting"],y,66); txt(d,["Link in bio"],y+10,56,CREAM,SANS)
    return fr
def sparkle(fr,gt):
    d=ImageDraw.Draw(fr)
    for x,y,r,ph,c in spark:
        a=0.5+0.5*math.sin(gt*2.2+ph); rr=r*(0.4+0.8*a); yy=(y-12*gt)%H
        if 200<yy<1700 and 60<x<1020 and not (k_cur!="end" and 260<yy<1700 and 70<x<1010): pass
        d.ellipse((x-rr,yy-rr,x+rr,yy+rr),fill=c)
    return fr
k_cur=""
if PREVIEW:
    for i,(k,img,card,dur) in enumerate(prep):
        k_cur=k
        for t in ([0.6,2.4,4.5] if k=="ba" else [1.0]): sparkle(render(k,img,card,t,dur),t).save(S+f"prev_{i}_{t}.jpg",quality=85)
    sys.exit()
total=sum(s[3] for s in prep)
subprocess.run(["python3","/home/claude/mibblora-media/tools/2026-12-13/music.py",str(total),S+"music.wav"],check=True)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",S+"music.wav",
 "-c:v","libx264","-profile:v","main","-level","4.0","-preset","veryfast","-crf","19","-bf","0","-g","30","-pix_fmt","yuv420p",
 "-c:a","aac","-b:a","128k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
XF=0.3; prev=None; gt=0.0
for i,(k,img,card,dur) in enumerate(prep):
    k_cur=k
    for n in range(int(round(dur*FPS))):
        t=n/FPS; fr=render(k,img,card,t,dur)
        if prev is not None and t<XF: fr=Image.blend(prev,fr,t/XF)
        proc.stdin.write(sparkle(fr,gt).tobytes()); gt+=1/FPS
    prev=render(k,img,card,dur,dur)
proc.stdin.close(); proc.wait(); print("done",total,proc.returncode)
