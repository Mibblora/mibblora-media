from PIL import Image, ImageDraw;import numpy as np
from scipy import ndimage as nd
im=Image.open('/tmp/w/d/hp-13.png').convert('L').crop((398,223,1297,1973));a=np.asarray(im)
line=a<170
line=nd.binary_dilation(line,iterations=1)
lab,n=nd.label(~line);sizes=nd.sum(np.ones_like(lab),lab,range(1,n+1))
print(n,(sizes>400).sum())
rng=np.random.default_rng(1);pal=rng.integers(60,255,(n+1,3));pal[0]=0
out=pal[lab].astype(np.uint8);out[line]=0
o=Image.fromarray(out);d=ImageDraw.Draw(o)
for i in np.argsort(-sizes)[:60]:
    cy,cx=nd.center_of_mass(lab==i+1);d.text((cx,cy),str(i+1),fill=(0,0,0))
o.save('seg.png');np.save('/tmp/w/d/lab.npy',lab);np.save('/tmp/w/d/line.npy',line)
from PIL import Image, ImageFilter;import numpy as np
from scipy import ndimage as nd
lab=np.load('lab.npy');line=np.load('line.npy');n=lab.max()
H,W=lab.shape
sizes=nd.sum(np.ones_like(lab),lab,range(0,n+1))
def L(x,y): return int(lab[y,x])
dino_pts=[(380,990),(485,697),(600,1100),(510,1400),(300,1300),(250,1500),(170,1420),(100,1200),(700,530),(330,800),(650,1350),(60,1100),(560,880),(585,1080),(620,1060),(575,1110),(640,1090)]
dino={L(x,y) for x,y in dino_pts}-{0}
print('dino',[(d,sizes[d]) for d in dino])
col={}
sky=L(450,30); col[sky]=(178,222,247)
col[L(720,225)]=(255,214,70)         # sun
col[L(200,250)]=(255,255,255)        # cloud
col[L(150,700)]=(150,140,205)        # mountain left
col[L(850,740)]=(170,160,215)        # mountain right
col[L(160,830)]=(110,200,215)        # lake
col[L(640,775)]=(240,120,150)        # tongue
for d in dino: col[d]=(232,128,52)
col[sky]=(178,222,247)
FLOW=[(240,90,90),(255,170,60),(250,215,80),(200,120,220),(250,140,190),(120,170,240),(255,120,80)]
rng=np.random.default_rng(7)
objs=nd.find_objects(lab)
for i in range(1,n+1):
    if i in col or objs[i-1] is None: continue
    m=lab==i; sl=objs[i-1]
    y0,y1=max(sl[0].start-10,0),min(sl[0].stop+10,H); x0,x1=max(sl[1].start-10,0),min(sl[1].stop+10,W)
    sub=lab[y0:y1,x0:x1]; mm=sub==i
    ring=nd.binary_dilation(mm,iterations=9)&~mm
    nb=sub[ring]; nb=nb[(nb!=0)&(nb!=i)]
    par=np.bincount(nb).argmax() if len(nb) else 0
    cy=(sl[0].start+sl[0].stop)/2
    if sizes[i]>2500:
        if cy<560: col[i]=(178,222,247)
        elif cy>1200 and sizes[i]<14000: col[i]=FLOW[rng.integers(len(FLOW))]
        else:
            g=rng.integers(0,3); col[i]=[(140,205,110),(120,190,95),(165,215,120)][g]
    else:
        if par in dino: col[i]=(196,92,40)
        elif par==0: col[i]=(255,255,255)
        elif par==sky or cy<560: col[i]=FLOW[rng.integers(len(FLOW))] if sizes[i]>150 else (178,222,247)
        else: col[i]=FLOW[rng.integers(len(FLOW))] if sizes[i]>120 else (120,190,95)
pal=np.zeros((n+1,3),np.uint8)
for k,v in col.items(): pal[k]=v
img=pal[lab]
# keep original line art on top (multiply)
orig=np.asarray(Image.open('/tmp/w/d/hp-13.png').convert('L').crop((398,223,1297,1973))).astype(float)/255
out=(img.astype(float)*orig[...,None]).clip(0,255).astype(np.uint8)
# fill the dilated-gap pixels with nearest region color so no white halos
gap=line&(orig>0.66)
idx=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True)
near=img[idx[0],idx[1]]
out[gap]=(near[gap].astype(float)*orig[gap][:,None]).astype(np.uint8)
Image.fromarray(out).save('p13_colored.png')
