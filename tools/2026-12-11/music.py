# Brahms' Lullaby (Wiegenlied, Johannes Brahms 1868, public domain), newly synthesized: soft music box + warm pad bass + tiny bell shimmer, 3/4
import numpy as np, wave, sys
SR=48000; bpm=80; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 14.0
N={'C3':130.81,'F3':174.61,'G3':196.0,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25}
mel=[('E4',.5),('E4',.5),('G4',2),('E4',.5),('E4',.5),('G4',2),('E4',.5),('G4',.5),('C5',1),('B4',1.5),('A4',.5),('A4',1),('G4',1),
     ('D4',.5),('E4',.5),('F4',1),('D4',1),('D4',.5),('E4',.5),('F4',2),('D4',.5),('F4',.5),('B4',.5),('A4',.5),('G4',1),('B4',1),('C5',3)]
bass=['C3','C3','C3','G3','G3','G3','G3','C3','C3']
out=np.zeros(int(SR*(DUR+8)))
def tone(f,dur,amp,partials=((1,1),(2,.25),(3,.08),(5.4,.05)),decay=2.0):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.35)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.004)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.25
for n,b in mel:
    add(tone(N[n]*2,b*q+1.4,0.25),t); add(tone(N[n]*4,b*q+.6,0.03,decay=5),t+0.01); t+=b*q
t=0.25+q  # bass starts on first downbeat after the pickup
for n in bass:
    add(tone(N[n],3*q+1.2,0.12,partials=((1,1),(2,.2)),decay=0.7),t); t+=3*q
rng=np.random.default_rng(1211)
for k in range(10):  # sparse high shimmer
    add(tone(rng.choice([2093.0,2349.3,2637.0]),1.2,0.02,decay=3),0.6+k*1.4+rng.uniform(0,.3))
rev=out.copy()
for dl,g in [(0.05,.25),(0.12,.18),(0.21,.12),(0.33,.08),(0.5,.04)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
