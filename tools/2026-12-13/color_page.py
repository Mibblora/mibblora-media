# Digitally color unicorn page 76 (rainbow + clouds) by flood-fill regions (segment.py) + fitted rainbow arcs (arcs.py)
from PIL import Image;import numpy as np
from scipy import ndimage as nd
S="/tmp/w/u/"
lab=np.load(S+'lab.npy');line=np.load(S+'line.npy');n=lab.max();H,W=lab.shape
fits=np.load(S+'arcfits.npy');xmax=np.load(S+'arcxmax.npy')
sizes=nd.sum(np.ones_like(lab),lab,range(0,n+1))
def L(x,y): return int(lab[y,x])
BG={L(1080,196),L(640,306),L(380,700),L(1440,1550),L(800,2600),L(1550,2300)}-{0}
body=L(1200,1400)
for x,y in [(1550,2436),(1560,2400)]:
    if L(x,y): BG.add(L(x,y))
BODY=(250,236,250)
col={b:(255,255,255) for b in BG}
col[body]=BODY
for x,y in [(1204,716),(644,2224)]: col[L(x,y)]=BODY         # far ear, back leg
for x,y in [(1100,544),(1096,630),(1086,714),(1086,796)]:   # horn
    if L(x,y): col[L(x,y)]=(250,212,110)
for x,y in [(1330,2170),(666,2464),(1146,2580),(110,2308)]: # hooves
    if L(x,y): col[L(x,y)]=(244,190,120)
for x,y in [(1000,1366),(1000,1372),(996,1380),(520,1780),(530,1790)]:  # heart cheek, hip clover
    if L(x,y) and L(x,y)!=body: col[L(x,y)]=(245,140,180)
MANE=[(240,130,180),(190,150,235),(130,200,235),(150,225,200),(250,175,200),(165,135,225),(120,185,230)]
rng=np.random.default_rng(13)
objs=nd.find_objects(lab)
cent={}
for i in range(1,n+1):
    if i in col or objs[i-1] is None: continue
    sl=objs[i-1]; cy=(sl[0].start+sl[0].stop)/2; cx=(sl[1].start+sl[1].stop)/2
    y0,y1=max(sl[0].start-10,0),min(sl[0].stop+10,H); x0,x1=max(sl[1].start-10,0),min(sl[1].stop+10,W)
    sub=lab[y0:y1,x0:x1]; mm=sub==i
    ring=nd.binary_dilation(mm,iterations=9)&~mm
    nb=sub[ring]; nb=nb[(nb!=0)&(nb!=i)]
    par=np.bincount(nb).argmax() if len(nb) else 0
    if np.hypot(cx-1090,cy-1160)<110 or np.hypot(cx-1360,cy-1080)<90: col[i]=(255,255,255)   # eyes stay white
    elif par in BG and par!=body: col[i]=(255,255,255)                                     # cloud bits
    elif sizes[i]<250: col[i]=BODY if par==body else (255,255,255)
    else: col[i]=MANE[rng.integers(len(MANE))]
pal=np.zeros((n+1,3),np.uint8)
for k,v in col.items(): pal[k]=v
img=pal[lab].copy()
# rainbow bands between fitted arcs, only on background sky regions
yy,xx=np.mgrid[0:H,0:W]
arcs=[np.polyval(f,xx[0]) for f in fits]
BANDS=[(242,120,140),(250,185,110),(250,228,120),(140,210,160)]
bgmask=np.isin(lab,list(BG))
rbmask=np.isin(lab,[L(1080,196),L(640,306),L(380,700)])
for k in range(4):
    m=(yy>arcs[k][None,:])&(yy<arcs[k+1][None,:])&(xx<=min(xmax[k],xmax[k+1])+16)&rbmask
    img[m]=BANDS[k]
# light sky above the rainbow (region above outer arc)
sky=bgmask&(yy<arcs[0][None,:])&(lab==L(1080,196)); img[sky]=(214,234,250)
orig=np.asarray(Image.open(S+'hp-76.png').convert('L').crop((480,285,2070,3015))).astype(float)/255
out=(img.astype(float)*orig[...,None]).clip(0,255).astype(np.uint8)
gap=line&(orig>0.66)
idx=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True)
src=img.copy()
near=src[idx[0],idx[1]]
out[gap]=(near[gap].astype(float)*orig[gap][:,None]).astype(np.uint8)
Image.fromarray(out).save(S+'p76_colored.png')
Image.fromarray(out).resize((W//2,H//2)).save(S+'p76_small.png')
