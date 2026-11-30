# Stories 2026-11-30: reel teaser + peek inside (T. rex under the moon, page 29)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/d/"; O="/home/claude/mibblora-media/stories/2026-11-30/"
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
def coloring(p):
    im=Image.open(f"{S}p{p}-{p:02d}.png").convert("RGB"); im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.97)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); pad=20
    return im.crop((max(xs.min()-pad,0),max(ys.min()-pad,0),xs.max()+pad,ys.max()+pad))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=(255,255,255),b=12):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
bg=base(); d=ImageDraw.Draw(bg)
f=font(SANS,38); lab="NEW REEL TONIGHT"; w=d.textlength(lab,font=f)
d.rounded_rectangle(((W-w)/2-26,270,(W+w)/2+26,334),20,fill=GOLD); d.text(((W-w)/2,280),lab,font=f,fill=NAVY)
h=framed(fit(Image.open("/tmp/w/frame_hook.jpg").convert("RGB"),600,1066),CREAM,10); bg.paste(h,((W-h.width)//2,380))
y=380+h.height+45; txt(d,["New post on our profile"],y,46,CREAM,SANS)
bg.save(O+"story_dino_teaser.jpg",quality=92); print("s1",y)
bg=base(); d=ImageDraw.Draw(bg)
txt(d,["Peek inside"],270,104)
c=framed(fit(coloring(29),740,980)); bg.paste(c,((W-c.width)//2,440))
y=440+c.height+40; y=txt(d,["Little Dino Coloring Journey"],y,46,CREAM,SANS); y=txt(d,["Link in bio"],y+14,52,GOLD,SANS)
bg.save(O+"story_peek_inside.jpg",quality=92); print("s2",y)
