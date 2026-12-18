# Stories 2026-12-18: teaser for tonight's reel (both covers) + peek inside (christmas-stars page 10, pictures only)
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; O="/home/claude/mibblora-media/stories/2026-12-18/"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def base(seed):
    bg=Image.new("RGB",(W,H),NAVY); g=Image.new("L",(W,H),0)
    ImageDraw.Draw(g).ellipse((-200,300,W+200,H-200),fill=90); g=g.filter(ImageFilter.GaussianBlur(220))
    bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,g); d=ImageDraw.Draw(bg); random.seed(seed)
    for _ in range(110):
        x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(2,5); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255))
    return bg
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.15)
    return y
def coloring(f):
    im=Image.open(S+f).convert("RGB"); a=np.asarray(im).min(2); ys,xs=np.where(a<200); p=30
    return im.crop((max(xs.min()-p,0),max(ys.min()-p,0),xs.max()+p,ys.max()+p))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=(255,255,255),b=14):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
# Story 1: teaser with both covers
bg=base(1218); d=ImageDraw.Draw(bg)
txt(d,["One week until","Christmas"],280,104)
a=framed(fit(Image.open(S+"front_ef.png").convert("RGB"),470,900),CREAM,10)
b=framed(fit(Image.open(S+"front_cs.png").convert("RGB"),470,900),CREAM,10)
gap=36; x0=(W-(a.width+b.width+gap))//2; y0=560
bg.paste(a,(x0,y0)); bg.paste(b,(x0+a.width+gap,y0))
y=y0+max(a.height,b.height)+60
y=txt(d,["Two cozy Christmas books"],y,52,CREAM,SANS)
txt(d,["New reel tonight on our profile"],y+30,46,GOLD,SANS)
print("s1",y); bg.save(O+"story_one_week_teaser.jpg",quality=92)
# Story 2: peek inside, polar bear holding a star (christmas-stars page 10)
bg=base(10); d=ImageDraw.Draw(bg)
txt(d,["Peek inside"],270,104)
c=framed(fit(coloring("cs-10.png"),760,1000)); bg.paste(c,((W-c.width)//2,440))
y=440+c.height+40; y=txt(d,["A little bear and his star"],y,46,CREAM,SANS); y=txt(d,["Link in bio"],y+14,52,GOLD,SANS)
print("s2",y); bg.save(O+"story_peek_inside.jpg",quality=92)
