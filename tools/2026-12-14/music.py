# "Good King Wenceslas" (J. M. Neale 1853 / Piae Cantiones 1582, public domain), newly synthesized: bright music box + sleigh bells + soft bass, 4/4
import numpy as np, wave, sys
SR=48000; bpm=112; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0
N={'G2':98.0,'C3':130.81,'D3':146.83,'G3':196.0,'D4':293.66,'E4':329.63,'F#4':369.99,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25,'D5':587.33}
ph=[('G4',1),('G4',1),('G4',1),('A4',1),('G4',1),('G4',1),('D4',2),('E4',1),('D4',1),('E4',1),('F#4',1),('G4',2),('G4',2)]
mel=ph+ph+[('D5',1),('C5',1),('B4',1),('A4',1),('B4',1),('A4',1),('G4',2),('E4',1),('D4',1),('E4',1),('F#4',1),('G4',2),('G4',2)]
bass=['G2','G2','C3','D3','G2','G2','C3','D3','G2','D3','C3','D3']
out=np.zeros(int(SR*(DUR+8)))
def tone(f,dur,amp,partials=((1,1),(2,.3),(3,.1),(4.2,.06)),decay=2.4):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.35)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.2
for n,b in mel:
    add(tone(N[n]*2,b*q+1.0,0.25),t); add(tone(N[n]*4,b*q*.6+.3,0.035,decay=5),t+0.008); t+=b*q
t=0.2
for n in bass:
    add(tone(N[n],4*q+0.6,0.14,partials=((1,1),(2,.25)),decay=0.9),t); t+=4*q
rng=np.random.default_rng(1214)
def bells(st,amp):
    n=int(SR*0.18); tt=np.arange(n)/SR
    s=rng.standard_normal(n)*np.exp(-tt*28)
    s=np.diff(np.concatenate([[0],s]))  # brighten
    for f in (5200,6600,7900): s+=0.25*np.sin(2*np.pi*f*tt)*np.exp(-tt*22)
    add(amp*s,st)
t=0.2
while t<DUR:
    bells(t,0.05); bells(t+q/2,0.03); t+=q
rev=out.copy()
for dl,g in [(0.04,.22),(0.11,.16),(0.19,.1),(0.3,.06),(0.45,.03)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
