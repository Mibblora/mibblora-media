# Segment unicorn page 76 (rainbow + clouds) into fillable regions
from PIL import Image, ImageDraw, ImageFont;import numpy as np
from scipy import ndimage as nd
S="/tmp/w/u/"
im=Image.open(S+'hp-76.png').convert('L').crop((480,285,2070,3015));a=np.asarray(im)
line=nd.binary_dilation(a<170,iterations=2)
lab,n=nd.label(~line);sizes=nd.sum(np.ones_like(lab),lab,range(1,n+1))
print(n,(sizes>400).sum(),im.size)
rng=np.random.default_rng(1);pal=rng.integers(90,255,(n+1,3));pal[0]=0
out=pal[lab].astype(np.uint8);out[line]=0
o=Image.fromarray(out);d=ImageDraw.Draw(o);f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26)
for i in np.argsort(-sizes)[:107]:
    cy,cx=nd.center_of_mass(lab==i+1);d.text((cx-20,cy-17),str(i+1),fill=(0,0,0),font=f)
o.resize((o.width//2,o.height//2)).save(S+'seg.png');np.save(S+'lab.npy',lab);np.save(S+'line.npy',line)
