# "Deck the Halls" (traditional Welsh melody, public domain), newly synthesized: celesta-like music box + glockenspiel sparkle + soft bells, 4/4
import numpy as np, wave, sys
SR=48000; bpm=120; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0
N={'G2':98.0,'C3':130.81,'D3':146.83,'E3':164.81,'F#4':369.99,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25,'D5':587.33,'E5':659.25}
l1=[('D5',1.5),('C5',.5),('B4',1),('A4',1),('G4',1),('A4',1),('B4',1),('G4',1),
    ('A4',.5),('B4',.5),('C5',.5),('A4',.5),('B4',1.5),('A4',.5),('G4',1),('F#4',1),('G4',2)]
l2=[('A4',1.5),('B4',.5),('C5',1),('A4',1),('B4',1.5),('C5',.5),('D5',1),('A4',1),
    ('B4',.5),('C5',.5),('D5',1),('E5',.5),('F#4',.5),('G4',1),('D5',1),('C5',2)]
mel=l1+l1+l2
bass=['G2','D3','G2','D3','G2','D3','G2','D3','E3','D3','G2','C3']
out=np.zeros(int(SR*(DUR+8)))
def tone(f,dur,amp,partials=((1,1),(3,.22),(5.4,.05)),decay=3.0):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.3)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.002)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.2
for n,b in mel:
    add(tone(N[n]*2,b*q+1.2,0.24),t); add(tone(N[n]*4,.5,0.03,partials=((1,1),),decay=7),t+0.006); t+=b*q
t=0.2
for n in bass:
    add(tone(N[n],2*q+0.5,0.13,partials=((1,1),(2,.3)),decay=1.1),t); t+=2*q
rng=np.random.default_rng(1218)
def bell(st,amp):
    n=int(SR*0.15); tt=np.arange(n)/SR
    s=np.diff(np.concatenate([[0],rng.standard_normal(n)*np.exp(-tt*30)]))
    for f in (5600,7100): s+=0.2*np.sin(2*np.pi*f*tt)*np.exp(-tt*20)
    add(amp*s,st)
t=0.2
while t<DUR:
    bell(t+q,0.04); bell(t+3*q,0.04); t+=4*q
rev=out.copy()
for dl,g in [(0.05,.22),(0.12,.15),(0.21,.1),(0.33,.06),(0.5,.03)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
