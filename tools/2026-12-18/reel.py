# Reel 2026-12-18: christmas-stars + enchanted-forest "Last call before Christmas" (no cutoff date stated; hook = one week left)
# Inputs in S: ef-86.png, ef-56.png, cs-54.png, cs-76.png (pdftoppm 300 dpi), cov_cs-1.png, cov_ef-1.png (cover.pdf 150 dpi)
import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; OUT="/home/claude/mibblora-media/reels/reel16_christmas_books_one_week.mp4"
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
def framed(im,col=CREAM,b=16):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
def front(f):
    c=Image.open(S+f).convert("RGB")
    return c.crop((int(c.width*0.508),int(c.height*0.012),int(c.width*0.99),int(c.height*0.988)))
CS=front("cov_cs-1.png"); EF=front("cov_ef-1.png"); CS.save(S+"front_cs.png"); EF.save(S+"front_ef.png")
def two_covers(h,gap=36):
    a=framed(fit(EF,2000,h),CREAM,8); b=framed(fit(CS,2000,h),CREAM,8)
    im=Image.new("RGB",(a.width+b.width+gap,max(a.height,b.height)),NAVY); im.paste(a,(0,0)); im.paste(b,(a.width+gap,0)); return im
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=85); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(38,60,106)),bg,glow)
random.seed(1218)
flakes=[(random.uniform(0,W),random.uniform(0,H),random.uniform(2,5),random.uniform(30,90)) for _ in range(85)]
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
slides=[("page","ef-86.png",["One week until","Christmas"],2.8,"Still need a little gift?"),
        ("page","cs-54.png",["Stories first,","then color"],2.7,"4 stories in each book"),
        ("page","ef-56.png",["40 pages","to color"],2.6,"Made for ages 3-6"),
        ("page","cs-76.png",["Order soon,","not last minute"],2.7,"Check Amazon delivery dates"),
        ("end",None,None,3.6,None)]
prep=[]
for k,src,card,dur,tag in slides:
    img=framed(fit(coloring(src),860,1020),(255,255,255)) if k=="page" else two_covers(700)
    prep.append((k,img,card,dur,tag))
def render(k,img,card,t,dur,tag):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.04*(t/dur)
    im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
    if k=="page":
        cy=1100; fr.paste(im,((W-im.width)//2,cy-im.height//2)); txt(d,card,190,96)
        f=font(SANS,38); w=d.textlength(tag,font=f); y0=cy+img.height//2+28
        d.rounded_rectangle(((W-w)/2-22,y0,(W+w)/2+22,y0+60),18,fill=GOLD); d.text(((W-w)/2,y0+8),tag,font=f,fill=NAVY)
    else:
        y=txt(d,["Last call for","Christmas gifts"],270,92)
        y0=y+40; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+50; txt(d,["Link in bio"],y,60,CREAM,SANS)
    return fr
def snow(fr,gt):
    d=ImageDraw.Draw(fr)
    for x,y,r,sp in flakes:
        yy=(y+sp*gt)%H; xx=x+14*math.sin(gt*0.6+y); d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(255,255,255))
    return fr
total=sum(s[3] for s in prep)
subprocess.run(["python3","music.py",str(total)],check=True)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","music.wav",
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
