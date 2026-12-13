# Fit the 5 rainbow arc lines of page 76 (column scan of line pixels), save polynomial fits
from PIL import Image;import numpy as np
from collections import Counter
a=np.asarray(Image.open('/tmp/w/u/hp-76.png').convert('L').crop((480,285,2070,3015)))
m=a<170
cols={}
for x in range(0,1500,4):
    c=m[:900,x]; ys=[];y=0
    while y<900:
        if c[y]:
            s=y
            while y<900 and c[y]: y+=1
            ys.append((s+y)/2)
        y+=1
    cols[x]=ys
print(Counter(len(v) for v in cols.values()))
for x in range(0,1500,100): print(x,[int(v) for v in cols[x]])
import pickle;pickle.dump(cols,open('/tmp/w/u/cols.pkl','wb'))
# iterative assignment of crossings to 5 arcs
base=[np.polyfit([x for x in range(200,704,4) if len(cols[x])>=5],[cols[x][k] for x in range(200,704,4) if len(cols[x])>=5],2) for k in range(5)]
fits=base
for it in range(4):
    pts=[[] for _ in range(5)]
    for x,ys in cols.items():
        for y in ys:
            d=[abs(y-np.polyval(f,x)) for f in fits]; k=int(np.argmin(d))
            if d[k]<(30 if it<2 else 22): pts[k].append((x,y))
    fits=[np.polyfit([p[0] for p in P],[p[1] for p in P],4 if it>0 else 3) for P in pts]
    print(it,[ (len(P),min(p[0] for p in P),max(p[0] for p in P)) for P in pts])
xmax=[max(p[0] for p in P) for P in pts]
np.save('/tmp/w/u/arcfits.npy',np.array(fits));np.save('/tmp/w/u/arcxmax.npy',np.array(xmax))
for x in (0,400,800,1100,1300): print(x,[int(np.polyval(f,x)) for f in fits])
