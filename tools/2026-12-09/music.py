# "Joy to the World" (Isaac Watts / Lowell Mason 1839, public domain), newly synthesized: bright glockenspiel/celesta + soft bells + light sleigh shaker
import numpy as np, wave, sys
SR=48000; bpm=96; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 14.0
N={'C4':261.63,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25,
   'C3':130.81,'F3':174.61,'G3':196.0,'A3':220.0,'E3':164.81}
ph=[('C5',1),('B4',.75),('A4',.25),('G4',1.5),('F4',.5),('E4',1),('D4',1),('C4',1.5),
    ('G4',.5),('A4',1.5),('A4',.5),('B4',1.5),('B4',.5),('C5',3)]
mel=ph+ph
bass=['C3','G3','C3','C3','F3','G3','G3','C3']*2   # one per 2 beats
out=np.zeros(int(SR*(DUR+6)))
def tone(f,dur,amp,partials=((1,1),(2,.3),(3,.1),(4.2,.06)),decay=2.4):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.4)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.2
for n,b in mel:
    add(tone(N[n]*2,b*q+1.0,0.26),t); add(tone(N[n]*4,b*q+.5,0.035,decay=4.5),t); t+=b*q
t=0.2
for n in bass:
    add(tone(N[n],2*q+1,0.14,partials=((1,1),(2,.3),(2.76,.1)),decay=1.1),t); t+=2*q
rng=np.random.default_rng(1209)
for k in range(int(DUR/q*2)):
    d=int(SR*0.05); nz=np.diff(np.concatenate([[0],rng.standard_normal(d)])); env=np.exp(-np.arange(d)/SR*70)
    add(nz*env*(0.045 if k%2==0 else 0.02),0.2+k*q/2)
rev=out.copy()
for dl,g in [(0.04,.2),(0.1,.15),(0.17,.1),(0.27,.06)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.2
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
