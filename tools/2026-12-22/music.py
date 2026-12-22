# Original melody (self-composed, no existing song): light winter waltz, celesta + soft bass + sleigh-bell shaker, G major 3/4
import numpy as np, wave, sys
SR=48000; bpm=112; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0; OUT=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
N={'G2':98.0,'C3':130.81,'D3':146.83,'E3':164.81,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25,'D5':587.33,'E5':659.25,'F#5':739.99,'G5':783.99}
a=[('B4',1),('D5',1),('G5',1),('F#5',1.5),('E5',.5),('D5',1),('E5',1),('C5',1),('A4',1),('B4',3),
   ('C5',1),('E5',1),('A4',1),('D5',1.5),('C5',.5),('B4',1),('A4',1),('B4',1),('F#5',1),('G5',3)]
mel=a*2
bass=['G2','G2','C3','G2','C3','D3','G2','G2','C3','D3','G2','G2']*2
out=np.zeros(int(SR*(DUR+10)))
def tone(f,dur,amp,partials=((1,1),(4,.12),(6.8,.04)),decay=3.0):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.25)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.2
for n,b in mel: add(tone(N[n]*2,b*q+1.2,0.22),t); t+=b*q
t=0.2
for n in bass: add(tone(N[n],3*q+0.5,0.13,partials=((1,1),(2,.3)),decay=1.0),t); t+=3*q
rng=np.random.default_rng(1222); t=0.2+q
while t<DUR:
    for k in (0,1):  # sleigh-bell shaker on beats 2 and 3
        n=int(SR*0.12); env=np.exp(-np.arange(n)/SR*40)
        noise=rng.standard_normal(n); bell=sum(np.sin(2*np.pi*f*np.arange(n)/SR) for f in (5200,6100,7300))
        add(0.02*env*(noise*0.4+bell*0.5),t+k*q)
    t+=3*q
rev=out.copy()
for dl,g in [(0.05,.22),(0.12,.15),(0.21,.09),(0.33,.05),(0.5,.025)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
