# Carousel 2026-12-19: Last-minute gifts for ages 3-6 (all 4 live books, gift guide)
# Inputs in S: cov_<book>.png (cover wrap 150 dpi), pages at 300 dpi:
# ef82, ef38, cs52, cs60, ld45, un46
import random, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1350; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; O="/home/claude/mibblora-media/posts/2026-12-19/"; os.makedirs(O,exist_ok=True)
N=8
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
        w=d.textlength(ln,font=f); d.text(((W-w)/2+3,y+3),ln,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),ln,font=f,fill=color); y+=int(size*1.22)
    return y
def chrome(bg,i):
    d=ImageDraw.Draw(bg); f=font(SANS,30,600)
    d.text((130,H-100),"@mibblora",font=f,fill=CREAM)
    s=f"{i}/{N}"; d.text((W-130-d.textlength(s,font=f),H-100),s,font=f,fill=CREAM)
def coloring(fn):
    im=Image.open(S+fn+".png").convert("RGB"); im=im.crop((0,int(im.height*0.05),im.width,int(im.height*0.95)))
    a=np.asarray(im).min(2); ys,xs=np.where(a<200); p=30
    return im.crop((max(xs.min()-p,0),max(ys.min()-p,0),min(xs.max()+p,im.width),min(ys.max()+p,im.height)))
def picture(fn):
    # colored story picture only (crop away the text above it)
    im=Image.open(S+fn+".png").convert("RGB"); a=np.asarray(im).astype(int)
    sat=a.max(2)-a.min(2); m=sat>40
    rows=np.where(m.mean(1)>0.3)[0]; cols=np.where(m[rows.min():rows.max()].mean(0)>0.3)[0]
    return im.crop((cols.min()+4,rows.min()+4,cols.max()-4,rows.max()-4))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def framed(im,col=CREAM,b=12):
    bg=Image.new("RGB",(im.width+2*b,im.height+2*b),col); bg.paste(im,(b,b)); return bg
def front(b,x0=0.508):
    c=Image.open(S+f"cov_{b}.png").convert("RGB")
    return c.crop((int(c.width*x0),int(c.height*0.012),int(c.width*0.99),int(c.height*0.988)))
EF=front("enchanted-forest"); CS=front("christmas-stars"); LD=front("little-dino",0.512); UN=front("unicorns")
covs=[EF,CS,LD,UN]
def save(bg,i,name):
    chrome(bg,i); bg.save(O+f"{i:02d}_{name}.jpg",quality=90); print(i,name)
def pill(d,lab,y,size=32):
    f=font(SANS,size); w=d.textlength(lab,font=f)
    d.rounded_rectangle(((W-w)/2-26,y,(W+w)/2+26,y+size+24),18,fill=GOLD); d.text(((W-w)/2,y+8),lab,font=f,fill=NAVY)


# 1 Cover: hook + all 4 covers fanned
bg=base(1901); d=ImageDraw.Draw(bg)
pill(d,"LAST-MINUTE GIFT GUIDE",140)
txt(d,["Last-minute gifts","for ages 3-6"],225,94)
angs=[9,3,-3,-9]; xs=[290,460,630,800]
for c,a,x in zip(covs,angs,xs):
    t=framed(fit(c,225,325),CREAM,8).convert("RGBA").rotate(a,expand=True,resample=Image.BICUBIC)
    bg.paste(t,(x-t.width//2,520+abs(a)*3),t)
d=ImageDraw.Draw(bg)
txt(d,["Pick by what they love"],1010,42,CREAM,SANS,600)
txt(d,["Swipe to find their match"],1080,38,GOLD,SANS,600)
save(bg,1,"cover")

# 2 Stake
bg=base(1902); d=ImageDraw.Draw(bg)
txt(d,["Still need one more gift?"],160,76)
txt(d,["No batteries, no screen,","and it fits under any tree."],290,42,CREAM,SANS,500)
p=framed(fit(coloring("ef38"),440,600),(255,255,255)); bg.paste(p,((W-p.width)//2,460))
txt(d,["A story and coloring book they","can open on Christmas morning."],1090,36,CREAM,SANS,500)
save(bg,2,"one_more_gift")

def match(i,seed,lab,head,img,body,name,bookline):
    bg=base(seed); d=ImageDraw.Draw(bg)
    pill(d,lab,130)
    txt(d,[head],215,70)
    p=framed(img,(255,255,255)); top=340
    bg.paste(p,((W-p.width)//2,top))
    y=txt(d,body,top+p.height+40,40,CREAM,SANS,500)
    txt(d,[bookline],y+14,32,GOLD,SANS,600)
    save(bg,i,name)
match(3,1903,"ANIMAL LOVER","Cozy forest friends",fit(coloring("ef82"),460,600),["4 Christmas stories and","40 pages to color."],"animal_lover","Christmas in the Enchanted Forest")
match(4,1904,"STAR GAZER","A secret in the sky",fit(coloring("cs52"),460,600),["4 magical Christmas stories","and 40 coloring pages."],"star_gazer","The Secret of the Christmas Stars")
match(5,1905,"DINO FAN","Friendly dinos to color",fit(coloring("ld45"),460,600),["Big, simple dinosaur pages","for little hands."],"dino_fan","Little Dino Coloring Journey")
match(6,1906,"UNICORN DREAMER","Rainbows and unicorns",fit(coloring("un46"),460,600),["4 unicorn stories and","40 pages to color."],"unicorn_dreamer","The Magical World of Unicorns")

# 7 Wrapping tip
bg=base(1907); d=ImageDraw.Draw(bg)
pill(d,"GIFT TIP",130)
txt(d,["Make it feel special"],215,72)
p=framed(fit(coloring("cs60"),440,560),(255,255,255)); bg.paste(p,((W-p.width)//2,340))
txt(d,["Wrap the book with a new box","of crayons and a little note:","\"Page one is for you.\""],340+p.height+40,40,CREAM,SANS,500)
save(bg,7,"make_it_special")

# 8 Recap + CTA
bg=base(1908); d=ImageDraw.Draw(bg)
txt(d,["Find their match"],130,80)
items=["Animal lover: Enchanted Forest","Star gazer: Christmas Stars","Dino fan: Little Dino","Unicorn dreamer: Unicorns"]
f=font(SANS,38,600); y=270
for it in items:
    w=d.textlength(it,font=f); d.text(((W-w)/2,y),it,font=f,fill=CREAM); y+=62
row=[framed(fit(c,190,275),CREAM,6) for c in covs]
tw=sum(r.width for r in row)+3*24; x=(W-tw)//2
for r in row: bg.paste(r,(x,560)); x+=r.width+24
txt(d,["Check the Amazon delivery date","for your area before you order."],890,38,CREAM,SANS,500)
txt(d,["Link in bio"],1060,64,GOLD,SANS)
save(bg,8,"find_their_match_link_in_bio")
