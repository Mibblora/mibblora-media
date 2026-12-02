# Reel 2026-12-02: enchanted-forest "Meet the 4 friends" (Mila, Fina, Lotti, Nala)
# Inputs in S (pdfimages story pictures s<page>-000.png, pages rendered at 300 dpi p<page>-<page>.png, cover at 150 dpi)
import subprocess, random, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; OUT="/home/claude/mibblora-media/reels/reel7_enchanted_forest_meet_the_friends.mp4"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def story(name):
    im=Image.open(S+name).convert("RGB"); return im.crop((4,4,im.width-4,im.height-4))
def coloring(fn):
    im=Image.open(S+fn).convert("RGB"); a=np.asarray(im).min(2)
    ys,xs=np.where(a<200); pad=30
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),xs.max()+pad,ys.max()+pad))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,paper=False,b=16):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),(255,255,255) if paper else CREAM); bg.paste(im,(b,b)); return bg
def story_panel(name,w=1000):
    im=story(name); r=w/im.width; return im.resize((w,int(im.height*r)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
cov=Image.open(S+"coverhi-1.png").convert("RGB")
front=cov.crop((int(cov.width*0.508),int(cov.height*0.012),int(cov.width*0.99),int(cov.height*0.988)))
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=90); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,glow)
random.seed(1202)
flakes=[(random.uniform(0,W),random.uniform(0,H),random.uniform(2,6),random.uniform(40,120)) for _ in range(90)]
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
slides=[("hook","s5-000.png",["Which friend will","they love most?"],2.8),
        ("friend","p6-06.png",["Mila,","the brave bunny"],2.3,"1/4"),
        ("friend","p30-30.png",["Fina,","the lantern fox"],2.3,"2/4"),
        ("friend","p58-58.png",["Lotti,","the kind kitten"],2.3,"3/4"),
        ("friend","p74-74.png",["Nala,","the spotted deer"],2.3,"4/4"),
        ("wide","s71-000.png",["4 stories,","40 pages to color"],2.2),
        ("end",None,None,3.2)]
prep=[]
for s in slides:
    k,src,card,dur=s[:4]; tag=s[4] if len(s)>4 else None
    if k=="friend": img=framed(fit(coloring(src),900,1100),paper=True)
    elif k in("wide","hook"): img=framed(story_panel(src))
    else: img=fit(front,820,1040)
    prep.append((k,img,card,dur,tag))
def render(k,img,card,t,dur,tag):
    fr=bg.copy(); d=ImageDraw.Draw(fr); z=1.0+0.05*(t/dur)
    im=img.resize((int(img.width*z),int(img.height*z)),Image.BILINEAR)
    if k=="hook":
        fr.paste(im,((W-im.width)//2,1150-im.height//2)); txt(d,card,250,96)
        txt(d,["Meet the forest friends"],1500,50,CREAM,SANS)
    elif k=="friend":
        cy=1120; fr.paste(im,((W-im.width)//2,cy-im.height//2))
        txt(d,card,190,96)
        f=font(SANS,36); w=d.textlength(tag,font=f); y0=cy+img.height//2+30
        d.rounded_rectangle(((W-w)/2-22,y0,(W+w)/2+22,y0+56),18,fill=GOLD); d.text(((W-w)/2,y0+7),tag,font=f,fill=NAVY)
    elif k=="wide":
        fr.paste(im,((W-im.width)//2,1060-im.height//2)); txt(d,card,280,96)
    else:
        y0=250; fr.paste(im,((W-im.width)//2,y0+(img.height-im.height)//2))
        y=y0+img.height+50; y=txt(d,["Pick your favorite friend"],y,66); txt(d,["Link in bio"],y+10,56,CREAM,SANS)
    return fr
def snow(fr,gt):
    d=ImageDraw.Draw(fr)
    for x,y,r,sp in flakes:
        yy=(y+sp*gt)%H; xx=x+18*math.sin(gt*0.8+y); d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(255,255,255))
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
