# 2026-12-24: Merry Christmas image post (1080x1350) + 2 stories (1080x1920)
# Inputs in S: cov_<book>.png (cover wrap 150 dpi), ef86.png (Enchanted Forest p86 at 300 dpi)
import random, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; R="/home/claude/mibblora-media/"
PO=R+"posts/2026-12-24/"; SO=R+"stories/2026-12-24/"; os.makedirs(PO,exist_ok=True); os.makedirs(SO,exist_ok=True)
def font(p,s,wt=700):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f
def base(W,H,seed):
    bg=Image.new("RGB",(W,H),NAVY); g=Image.new("L",(W,H),0)
    ImageDraw.Draw(g).ellipse((-200,H*0.18,W+200,H-120),fill=95); g=g.filter(ImageFilter.GaussianBlur(210))
    bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,g); d=ImageDraw.Draw(bg); random.seed(seed)
    for _ in range(int(W*H/14000)):
        x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(2,5); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255))
    return bg
def txt(d,W,lines,y,size,color=GOLD,fnt=SERIF,wt=700):
    f=font(fnt,size,wt)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.2)
    return y
def star(d,cx,cy,r,fill=GOLD):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.42
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=fill)
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=CREAM,b=8):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
def front(b,x0=0.508):
    c=Image.open(S+f"cov_{b}.png").convert("RGB")
    return c.crop((int(c.width*x0),int(c.height*0.012),int(c.width*0.99),int(c.height*0.988)))
covs=[front("enchanted-forest"),front("christmas-stars"),front("little-dino",0.512),front("unicorns")]
def cover_row(bg,y,mw,mh,gap=26):
    row=[framed(fit(c,mw,mh)) for c in covs]; tw=sum(r.width for r in row)+3*gap; x=(bg.width-tw)//2
    for r in row: bg.paste(r,(x,y)); x+=r.width+gap
    return y+max(r.height for r in row)
def coloring(f):
    im=Image.open(S+f).convert("RGB"); im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.95)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); p=30
    return im.crop((max(xs.min()-p,0),max(ys.min()-p,0),min(xs.max()+p,im.width),min(ys.max()+p,im.height)))

# Feed image 1080x1350
W,H=1080,1350; bg=base(W,H,2412); d=ImageDraw.Draw(bg)
star(d,W/2,175,46)
y=txt(d,W,["Merry Christmas"],250,112)
txt(d,W,["from all of us at Mibblora"],y+6,40,CREAM,SANS,600)
y=cover_row(bg,500,200,290)
d=ImageDraw.Draw(bg)
y=txt(d,W,["Thank you for coloring,","reading and dreaming with us."],y+70,40,CREAM,SANS,500)
txt(d,W,["Cozy stories and calm, happy","hours to you and your little ones."],y+30,40,CREAM,SANS,500)
f=font(SANS,30,600); s="@mibblora"; d.text(((W-d.textlength(s,font=f))/2,H-105),s,font=f,fill=GOLD)
bg.save(PO+"merry_christmas.jpg",quality=92)
feed=bg

# Story 1: greeting + post visual
W,H=1080,1920; bg=base(W,H,2413); d=ImageDraw.Draw(bg)
txt(d,W,["Merry Christmas"],300,104)
txt(d,W,["New post on our profile"],430,40,CREAM,SANS,600)
p=framed(fit(feed,760,950),CREAM,10); bg.paste(p,((W-p.width)//2,540))
d=ImageDraw.Draw(bg); txt(d,W,["Little Books. Big Adventures."],540+p.height+50,40,GOLD,SANS,600)
bg.save(SO+"story_merry_christmas.jpg",quality=92)

# Story 2: Christmas Eve coloring page (Enchanted Forest p86)
bg=base(W,H,2414); d=ImageDraw.Draw(bg)
star(d,W/2,300,34)
txt(d,W,["Christmas Eve page"],360,90)
txt(d,W,["One cozy page before bed"],480,40,CREAM,SANS,600)
p=framed(fit(coloring("ef86.png"),720,900),(255,255,255),14); bg.paste(p,((W-p.width)//2,580))
d=ImageDraw.Draw(bg); txt(d,W,["Christmas in the Enchanted Forest"],580+p.height+45,36,GOLD,SANS,600)
bg.save(SO+"story_christmas_eve_page.jpg",quality=92)
print("ok")
