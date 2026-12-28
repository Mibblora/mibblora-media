# Reel 2026-12-28: little-dino "Which dino is your kid?" (meet the 4 dinos, one fact each from the book's fact pages 4-11)
# Inputs in S: ld-25, ld-49, ld-69, ld-89 (pdftoppm 300 dpi), cov_ld.png (cover.pdf 150 dpi)
import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; OUT="/home/claude/mibblora-media/reels/reel21_little_dino_which_dino.mp4"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def coloring(fn):
    im=Image.open(S+fn).convert("RGB"); a=np.asarray(im).min(2).copy()
    a[:int(a.shape[0]*0.07)]=255  # ignore the small "DINO FUN!" running header
    ys,xs=np.where(a<200); pad=30
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),xs.max()+pad,ys.max()+pad))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=CREAM,b=16):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
def front(f):
    c=Image.open(S+f).convert("RGB")
    return c.crop((int(c.width*0.508),int(c.height*0.012),int(c.width*0.99),int(c.height*0.988)))
EF=front("cov_ld.png"); EF.save(S+"front_ld.png")
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=85); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(38,60,106)),bg,glow)
random.seed(1228)
# New-year confetti dots (gold/cream/soft green), no snow outside the Christmas phase
flakes=[(random.uniform(0,W),random.uniform(0,H),random.uniform(3,6),random.uniform(40,110),random.choice([GOLD,CREAM,(150,210,140)])) for _ in range(70)]
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
slides=[("page","ld-25.png",["Which dino","is your kid?"],3.0,"T. rex: the mighty meat eater"),
        ("page","ld-49.png",["Three horns?","Triceratops!"],2.6,"Means \"three-horned face\""),
        ("page","ld-69.png",["Back plates?","Stegosaurus!"],2.6,"Means \"roof lizard\""),
        ("page","ld-89.png",["Tail club?","Ankylosaurus!"],2.6,"Armored like a knight"),
        ("end",None,None,3.6,None)]
prep=[]
for k,src,card,dur,tag in slides:
    img=framed(fit(coloring(src),860,1020),(255,255,255)) if k=="page" else framed(fit(EF,700,820),CREAM,10)
    prep.append((k,img,card,dur,tag))
def render(k,img,card,t,dur,tag):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.04*(t/dur)
    im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
    if k=="page":
        cy=1100; fr.paste(im,((W-im.width)//2,cy-im.height//2)); txt(d,card,190,96)
        f=font(SANS,38); w=d.textlength(tag,font=f); y0=cy+img.height//2+28
        d.rounded_rectangle(((W-w)/2-22,y0,(W+w)/2+22,y0+60),18,fill=GOLD); d.text(((W-w)/2,y0+8),tag,font=f,fill=NAVY)
    else:
        y=txt(d,["Which dino","is yours?"],250,92)
        y0=y+40; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+50; txt(d,["Link in bio"],y,60,CREAM,SANS)
        txt(d,["4 dinos, 40 coloring pages"],y+90,40,GOLD,SANS)
    return fr
def snow(fr,gt):
    d=ImageDraw.Draw(fr)
    for x,y,r,sp,c in flakes:
        yy=(y+sp*gt)%H; xx=x+14*math.sin(gt*0.6+y); d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=c)
    return fr
total=sum(s[3] for s in prep)
import os; subprocess.run(["python3",os.path.join(os.path.dirname(os.path.abspath(__file__)),"music.py"),str(total),S+"music.wav"],check=True)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",S+"music.wav",
 "-c:v","libx264","-profile:v","main","-level","4.0","-preset","medium","-crf","19","-bf","0","-g","30","-pix_fmt","yuv420p",
 "-c:a","aac","-b:a","128k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
XF=0.3; gt=0.0; prev=None
for i,(k,img,card,dur,tag) in enumerate(prep):
    for n in range(int(round(dur*FPS))):
        t=n/FPS; fr=render(k,img,card,t,dur,tag)
        if prev is not None and t<XF: fr=Image.blend(prev,fr,t/XF)
        proc.stdin.write(snow(fr,gt).tobytes()); gt+=1/FPS
        if n==30: snow(fr.copy(),gt).save(S+f"prev_{i}.jpg")
    prev=render(k,img,card,dur,dur,tag)
proc.stdin.close(); proc.wait(); print("done",total)
