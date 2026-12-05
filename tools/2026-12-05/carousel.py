# Carousel 2026-12-05: Stocking stuffers for little artists (all 4 live books)
# Inputs in /tmp/w: cov_<book>.png (cover wrap 150 dpi), p_ef (EF p62), p_cs (CS p14), p_ld (LD p83), p_un (UN p38) at 300 dpi
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os
W,H=1080,1350; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228); RED=(196,52,58)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S="/tmp/w/"; O="/home/claude/mibblora-media/posts/2026-12-05/"; os.makedirs(O,exist_ok=True)
N=7
def font(p,s,wt=700):
    f=ImageFont.truetype(p,s)
    if p==SANS:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f
def base(seed):
    bg=Image.new("RGB",(W,H),NAVY); g=Image.new("L",(W,H),0)
    ImageDraw.Draw(g).ellipse((-200,200,W+200,H-100),fill=90); g=g.filter(ImageFilter.GaussianBlur(200))
    bg=Image.composite(Image.new("RGB",(W,H),(40,62,110)),bg,g); d=ImageDraw.Draw(bg); random.seed(seed)
    for _ in range(80):
        x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(2,5); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255))
    return bg
def txt(d,lines,y,size,color=GOLD,fnt=SERIF,wt=700):
    f=font(fnt,size,wt)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.2)
    return y
def chrome(bg,i):
    d=ImageDraw.Draw(bg); f=font(SANS,30,600)
    d.text((130,H-110),"@mibblora",font=f,fill=CREAM)
    s=f"{i}/{N}"; d.text((W-130-d.textlength(s,font=f),H-110),s,font=f,fill=CREAM)
def coloring(fn):
    im=Image.open(S+fn).convert("RGB"); im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.95)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); p=30
    return im.crop((max(xs.min()-p,0),max(ys.min()-p,0),min(xs.max()+p,im.width),min(ys.max()+p,im.height)))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=CREAM,b=12):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
def front(b,x0=0.508):
    c=Image.open(S+f"cov_{b}.png").convert("RGB")
    return c.crop((int(c.width*x0),int(c.height*0.012),int(c.width*0.99),int(c.height*0.988)))
EF=front("enchanted-forest"); CS=front("christmas-stars"); LD=front("little-dino",0.512); UN=front("unicorns")
def save(bg,i,name):
    chrome(bg,i); bg.save(O+f"{i:02d}_{name}.jpg",quality=90); print(i,name)

# 1 Cover: covers peeking out of a stocking
bg=base(1205); d=ImageDraw.Draw(bg)
f=font(SANS,32); lab="GIFT IDEAS"; w=d.textlength(lab,font=f)
d.rounded_rectangle(((W-w)/2-26,140,(W+w)/2+26,196),18,fill=GOLD); d.text(((W-w)/2,148),lab,font=f,fill=NAVY)
txt(d,["Stocking stuffers","for little artists"],225,92)
covs=[UN,LD,CS,EF]; angs=[14,5,-5,-14]; xs=[250,400,560,700]
for c,a,x in zip(covs,angs,xs):
    t=framed(fit(c,230,330),CREAM,6).convert("RGBA").rotate(a,expand=True,resample=Image.BICUBIC)
    bg.paste(t,(x-t.width//2+40,445+abs(a)*2),t)
d=ImageDraw.Draw(bg)
# stocking body
d.rounded_rectangle((300,760,700,1000),40,fill=RED)
d.polygon([(560,940),(700,880),(860,950),(880,1040),(820,1090),(560,1090)],fill=RED)
d.ellipse((760,960,890,1092),fill=RED)
d.rounded_rectangle((300,940,640,1090),60,fill=RED)
# cuff
d.rounded_rectangle((270,720,730,800),36,fill=CREAM)
for k in range(5): d.ellipse((330+k*85,860,350+k*85,880),fill=CREAM)
txt(d,["4 coloring books for ages 3-6"],1130,40,CREAM,SANS,600)
save(bg,1,"cover")

# 2 Stake slide
bg=base(1206); d=ImageDraw.Draw(bg)
txt(d,["Fits in a stocking"],170,84)
txt(d,["Light, flat and screen-free.","Stories or fun facts to share,","plus big pictures to color."],330,42,CREAM,SANS,500)
row=[framed(fit(c,200,290),CREAM,6) for c in covs[::-1]]
tw=sum(r.width for r in row)+3*24; x=(W-tw)//2
for r in row: bg.paste(r,(x,640)); x+=r.width+24
txt(d,["Pick the one that fits your kid"],1040,40,GOLD,SANS,600)
save(bg,2,"fits_in_a_stocking")

def book_slide(i,seed,head,cov,page,title,body,name):
    bg=base(seed); d=ImageDraw.Draw(bg)
    txt(d,[head],150,72)
    c=framed(fit(cov,360,520)); p=framed(fit(coloring(page),420,600),(255,255,255))
    x0=(W-c.width-p.width-30)//2; top=310
    bg.paste(c,(x0,top+(p.height-c.height)//2)); bg.paste(p,(x0+c.width+30,top))
    y=txt(d,[title],top+p.height+50,40,GOLD,SANS)
    txt(d,body,y+16,36,CREAM,SANS,500)
    save(bg,i,name)
book_slide(3,1207,"For the forest friend fan",EF,"p_ef.png","Christmas in the Enchanted Forest",["4 cozy Christmas stories","and 40 coloring pages."],"enchanted_forest")
book_slide(4,1208,"For the little star gazer",CS,"p_cs.png","The Secret of the Christmas Stars",["4 magical Christmas stories","and 40 coloring pages."],"christmas_stars")
book_slide(5,1209,"For the dino lover",LD,"p_ld.png","Little Dino Coloring Journey",["T. rex, Triceratops and friends,","with simple fun facts to share."],"little_dino")
book_slide(6,1210,"For the unicorn dreamer",UN,"p_un.png","The Magical World of Unicorns",["4 unicorn stories","and 40 coloring pages."],"unicorns")

# 7 Recap + CTA
bg=base(1211); d=ImageDraw.Draw(bg)
txt(d,["Your stocking list"],140,80)
items=["Forest friend fan: Enchanted Forest","Star gazer: Christmas Stars","Dino lover: Little Dino","Unicorn dreamer: Unicorns"]
f=font(SANS,38,600); y=290
for it in items:
    w=d.textlength(it,font=f); d.text(((W-w)/2,y),it,font=f,fill=CREAM); y+=64
txt(d,["Tip: tuck in a few crayons too"],y+20,36,GOLD,SANS,500)
row=[framed(fit(c,190,275),CREAM,6) for c in covs[::-1]]
tw=sum(r.width for r in row)+3*24; x=(W-tw)//2
for r in row: bg.paste(r,(x,700)); x+=r.width+24
txt(d,["All 4 books: Link in bio"],1080,52,GOLD,SANS)
save(bg,7,"stocking_list_link_in_bio")
