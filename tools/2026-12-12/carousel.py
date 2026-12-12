# Carousel 2026-12-12: Keep kids busy over winter break (all 4 live books, parent tip)
# Inputs in S: cov_<book>.png (cover wrap 150 dpi), pages at 300 dpi:
# ef48 (EF story picture, Lotti), ef64, ef46, cs62, cs16, ld41, un74, un14
import random, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1350; NAVY=(14,27,56); GOLD=(236,196,104); CREAM=(255,246,228)
SERIF="/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf"
SANS="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
S=sys.argv[1].rstrip("/")+"/"; O="/home/claude/mibblora-media/posts/2026-12-12/"; os.makedirs(O,exist_ok=True)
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

# 1 Cover
bg=base(1212); d=ImageDraw.Draw(bg)
pill(d,"WINTER BREAK IDEAS",140)
txt(d,["Keep them busy","over winter break"],225,90)
pages=[coloring("cs16"),coloring("ef46"),coloring("un14")]
angs=[8,0,-8]; xs=[290,540,790]
for p,a,x in zip(pages,angs,xs):
    t=framed(fit(p,270,390),(255,255,255),10).convert("RGBA").rotate(a,expand=True,resample=Image.BICUBIC)
    bg.paste(t,(x-t.width//2,500+abs(a)*4 if a else 470),t)
d=ImageDraw.Draw(bg)
txt(d,["5 cozy, screen-free ideas for ages 3-6"],1000,40,CREAM,SANS,600)
txt(d,["Save it for the slow days"],1070,38,GOLD,SANS,600)
save(bg,1,"cover")

# 2 Stake
bg=base(1213); d=ImageDraw.Draw(bg)
txt(d,["Long days at home?"],160,82)
txt(d,["Little ones do best with a simple","rhythm and small things","to look forward to."],310,42,CREAM,SANS,500)
p=framed(fit(coloring("cs62"),420,560),(255,255,255)); bg.paste(p,((W-p.width)//2,520))
save(bg,2,"long_days_at_home")

def idea(i,seed,num,head,img,body,name,bookline):
    bg=base(seed); d=ImageDraw.Draw(bg)
    pill(d,f"IDEA {num}",130)
    txt(d,[head],215,72)
    p=framed(img,(255,255,255)); top=340
    bg.paste(p,((W-p.width)//2,top))
    y=txt(d,body,top+p.height+40,40,CREAM,SANS,500)
    txt(d,[bookline],y+14,32,GOLD,SANS,600)
    save(bg,i,name)
idea(3,1214,1,"Start with a story",fit(picture("ef48"),820,560),["Read one short story together","after breakfast."],"start_with_a_story","Christmas in the Enchanted Forest")
idea(4,1215,2,"Color a new friend",fit(coloring("ef64"),460,620),["Let them pick a page","with a friend from the story."],"color_a_new_friend","Christmas in the Enchanted Forest")
idea(5,1216,3,"Dino hour",fit(coloring("ld41"),460,620),["Color a dinosaur, then share","a fun fact from the book."],"dino_hour","Little Dino Coloring Journey")
idea(6,1217,4,"Quiet time",fit(coloring("un74"),460,620),["After lunch: soft music","and a calm unicorn page."],"quiet_time","The Magical World of Unicorns")

# 7 Fridge gallery: pages hung on a string
bg=base(1218); d=ImageDraw.Draw(bg)
pill(d,"IDEA 5",130)
txt(d,["Make a home gallery"],215,72)
d.arc((60,240,1020,560),20,160,fill=CREAM,width=5)
for p,x,a in [(coloring("cs16"),250,6),(coloring("ef46"),540,0),(coloring("un14"),830,-6)]:
    t=framed(fit(p,250,360),(255,255,255),8).convert("RGBA").rotate(a,expand=True,resample=Image.BICUBIC)
    y=520 if a==0 else 470
    bg.paste(t,(x-t.width//2,y),t)
    d=ImageDraw.Draw(bg); d.rounded_rectangle((x-12,y-26,x+12,y+30),6,fill=GOLD)
txt(d,["Hang up their finished pages","and let them give you the tour."],960,40,CREAM,SANS,500)
save(bg,7,"home_gallery")

# 8 Recap + CTA
bg=base(1219); d=ImageDraw.Draw(bg)
txt(d,["Your winter break rhythm"],130,74)
items=["1  Start with a story","2  Color a new friend","3  Dino hour","4  Quiet time","5  Home gallery"]
f=font(SANS,40,600); x0=300; y=270
for it in items:
    d.text((x0,y),it,font=f,fill=CREAM); y+=64
row=[framed(fit(c,190,275),CREAM,6) for c in covs]
tw=sum(r.width for r in row)+3*24; x=(W-tw)//2
for r in row: bg.paste(r,(x,650)); x+=r.width+24
txt(d,["4 story and coloring books","for ages 3-6"],960,40,CREAM,SANS,500)
txt(d,["Link in bio"],1090,60,GOLD,SANS)
save(bg,8,"rhythm_link_in_bio")
