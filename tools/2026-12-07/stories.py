# Stories 2026-12-07: before/after teaser (T. rex p13 blank vs digitally colored) + peek inside (p77 Ankylosaurus)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/d/"; O="/home/claude/mibblora-media/stories/2026-12-07/"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([700])
        except Exception: pass
    return f
def base():
    bg=Image.new("RGB",(W,H),NAVY); g=Image.new("L",(W,H),0)
    ImageDraw.Draw(g).ellipse((-200,300,W+200,H-200),fill=90); g=g.filter(ImageFilter.GaussianBlur(220))
    return Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,g)
def txt(d,lines,y,size,color=GOLD,fnt=SERIF):
    f=font(fnt,size)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.15)
    return y
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=(255,255,255),b=12):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
# 1 teaser
bg=base(); d=ImageDraw.Draw(bg)
f=font(SANS,38); lab="NEW REEL TONIGHT"; w=d.textlength(lab,font=f)
d.rounded_rectangle(((W-w)/2-26,270,(W+w)/2+26,334),20,fill=GOLD); d.text(((W-w)/2,280),lab,font=f,fill=NAVY)
raw=Image.open(S+"hp-13.png").convert("RGB").crop((398,223,1297,1973)); col=Image.open(S+"p13_colored.png").convert("RGB")
PH=860; y0=420; gap=24
L=fit(raw,1000,PH); R=fit(col,1000,PH); x0=(W-(L.width+R.width+gap+24))//2
for i,(im,l) in enumerate([(L,"BEFORE"),(R,"AFTER")]):
    fr=framed(im,CREAM,6); x=x0+i*(L.width+gap+12); bg.paste(fr,(x,y0))
    f2=font(SANS,32); w=d.textlength(l,font=f2); cx=x+fr.width/2
    d.rounded_rectangle((cx-w/2-18,y0+fr.height-58,cx+w/2+18,y0+fr.height-10),16,fill=NAVY); d.text((cx-w/2,y0+fr.height-53),l,font=f2,fill=CREAM)
y=y0+PH+12+50; y=txt(d,["Blank page to big roar"],y,70); txt(d,["New reel tonight on our profile"],y+16,44,CREAM,SANS)
bg.save(O+"story_before_after_teaser.jpg",quality=92); print("s1",y)
# 2 peek inside p77
bg=base(); d=ImageDraw.Draw(bg)
txt(d,["Peek inside"],270,104)
im=Image.open(S+"sp-77.png").convert("RGB"); im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.97)))
a=np.asarray(im).min(2); ys,xs=np.where(a<200); p=20
im=im.crop((max(xs.min()-p,0),max(ys.min()-p,0),min(xs.max()+p,im.width),min(ys.max()+p,im.height)))
c=framed(fit(im,740,980)); bg.paste(c,((W-c.width)//2,440))
y=440+c.height+40; y=txt(d,["Little Dino Coloring Journey"],y,46,CREAM,SANS); y=txt(d,["Link in bio"],y+14,52,GOLD,SANS)
bg.save(O+"story_peek_inside.jpg",quality=92); print("s2",y)
