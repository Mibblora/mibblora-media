# Stories 2026-12-06: before/after teaser (Pippa, p28 vs story picture p26) + peek inside (p40, picture only)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, random
W,H=1080,1920; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/"; O="/home/claude/mibblora-media/stories/2026-12-06/"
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
def framed(im,col=(255,255,255),b=12):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
# 1 teaser: split before/after
bg=base(1261); d=ImageDraw.Draw(bg)
f=font(SANS,38); lab="SECOND ADVENT SUNDAY"; w=d.textlength(lab,font=f)
d.rounded_rectangle(((W-w)/2-26,270,(W+w)/2+26,334),20,fill=GOLD); d.text(((W-w)/2,280),lab,font=f,fill=NAVY)
PW,PH=420,620
left=Image.new("RGB",(PW,PH),(255,255,255)); c=fit(coloring("hp-28.png"),PW-24,PH-24); left.paste(c,((PW-c.width)//2,(PH-c.height)//2))
st=Image.open(S+"img26-000.png").convert("RGB"); st=st.crop((6,6,st.width-6,st.height-6)); r=PH/st.height
st=st.resize((int(st.width*r)+1,PH),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)); right=st.crop((0,0,PW,PH))
y0=430; gap=30; x0=(W-(2*PW+gap+24))//2
for i,(im,l) in enumerate([(left,"BEFORE"),(right,"AFTER")]):
    fr=framed(im,CREAM,6); x=x0+i*(PW+gap+12); bg.paste(fr,(x,y0))
    f2=font(SANS,32); w=d.textlength(l,font=f2); cx=x+fr.width/2
    d.rounded_rectangle((cx-w/2-18,y0+fr.height-58,cx+w/2+18,y0+fr.height-10),16,fill=NAVY); d.text((cx-w/2,y0+fr.height-53),l,font=f2,fill=CREAM)
y=y0+PH+12+60; y=txt(d,["Watch Pippa come to life"],y,70); txt(d,["New reel tonight on our profile"],y+20,44,CREAM,SANS)
bg.save(O+"story_before_after_teaser.jpg",quality=92); print("s1",y)
# 2 peek inside p40
bg=base(1262); d=ImageDraw.Draw(bg)
txt(d,["Peek inside"],270,104)
c=framed(fit(coloring("hp-40.png"),740,980)); bg.paste(c,((W-c.width)//2,440))
y=440+c.height+40; y=txt(d,["The Secret of the Christmas Stars"],y,44,CREAM,SANS); y=txt(d,["Link in bio"],y+14,52,GOLD,SANS)
bg.save(O+"story_peek_inside.jpg",quality=92); print("s2",y)
