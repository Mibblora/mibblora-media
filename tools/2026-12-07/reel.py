# Reel 2026-12-07: Little Dino Coloring Journey, before/after (T. rex p13 colored digitally by flood fill, see color_page.py)
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H,FPS=1080,1920,30
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/d/"; OUT="/home/claude/mibblora-media/reels/reel10_little_dino_before_after.mp4"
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
cov=Image.open(S+"cov-1.png").convert("RGB")
front=cov.crop((int(cov.width*0.512),int(cov.height*0.012),int(cov.width*0.988),int(cov.height*0.988)))
front.save(S+"dino_cover_front.png")
bg=Image.new("RGB",(W,H),NAVY); glow=Image.new("L",(W,H),0)
ImageDraw.Draw(glow).ellipse((-200,300,W+200,H-200),fill=90); glow=glow.filter(ImageFilter.GaussianBlur(220))
bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,glow)
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.12)
    return y
BH=1180
raw=Image.open(S+"hp-13.png").convert("RGB").crop((398,223,1297,1973))
before=fit(raw,2000,BH); after=fit(Image.open(S+"p13_colored.png").convert("RGB"),2000,BH)
BW=before.width
slides=[("ba",None,["Blank page","to big roar"],5.0),
        ("color",after,["Their dino,","their colors"],2.4),
        ("color",coloring(35),["40 pages","to color"],2.2),
        ("color",coloring(55),["Plus fun","dino facts"],2.2),
        ("color",coloring(79),["Made for","ages 3-6"],2.2),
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
        y=y0+img.height+50; y=txt(d,["Ready to roar?"],y,70); txt(d,["Link in bio"],y+10,56,CREAM,SANS)
    return fr
total=sum(s[3] for s in prep)
subprocess.run(["python3","/home/claude/mibblora-media/tools/2026-12-07/music.py",str(total)],check=True)
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/w/music.wav",
 "-c:v","libx264","-profile:v","main","-level","4.0","-preset","veryfast","-crf","19","-bf","0","-g","30","-pix_fmt","yuv420p",
 "-c:a","aac","-b:a","128k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
XF=0.3; prev=None
for i,(k,img,card,dur) in enumerate(prep):
    for n in range(int(round(dur*FPS))):
        t=n/FPS; fr=render(k,img,card,t,dur)
        if prev is not None and t<XF: fr=Image.blend(prev,fr,t/XF)
        proc.stdin.write(fr.tobytes())
        if i==0 and n in (20,140): fr.save(S+f"prev_0_{n}.jpg",quality=85)
        if i>0 and n==40: fr.save(S+f"prev_{i}.jpg",quality=85)
    prev=render(k,img,card,dur,dur)
proc.stdin.close(); proc.wait(); print("done",total,proc.returncode)
