# "Deck the Halls" (Welsh traditional, public domain), newly synthesized: music box/celesta + soft tubular bells + gentle sleigh shaker
import numpy as np, wave, sys
SR=48000; bpm=104; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 17.4
N={'C4':261.63,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.0,'A4':440.0,'Bb4':466.16,'C5':523.25,'D5':587.33,
   'F3':174.61,'C3':130.81,'Bb2':116.54,'G3':196.0,'A3':220.0,'D3':146.83}
ph1=[('C5',1.5),('Bb4',.5),('A4',1),('G4',1),('F4',1),('G4',1),('A4',1),('F4',1),
     ('G4',.5),('A4',.5),('Bb4',.5),('G4',.5),('A4',1.5),('G4',.5),('F4',1),('E4',1),('F4',2)]
mel=ph1+ph1
bass=['F3','C3','F3','C3','Bb2','F3','C3','F3']*2   # one per 4-beat bar
out=np.zeros(int(SR*(DUR+4)))
def tone(f,dur,amp,partials=((1,1),(2,.35),(3,.12),(5.4,.05)),decay=2.2):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.4)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.25
for n,b in mel:
    add(tone(N[n]*2,b*q+1.0,0.26),t); add(tone(N[n]*4,b*q+0.6,0.04,decay=4),t); t+=b*q
t=0.25
for n in bass:
    add(tone(N[n],4*q+1,0.15,partials=((1,1),(2,.3),(2.76,.1)),decay=0.9),t)
    add(tone(N[n]*1.5,q+.5,0.05,partials=((1,1),),decay=2.5),t+2*q)
    t+=4*q
rng=np.random.default_rng(12)
for k in range(int(DUR/q*2)):
    d=int(SR*0.06); nz=np.diff(np.concatenate([[0],rng.standard_normal(d)])); env=np.exp(-np.arange(d)/SR*60)
    add(nz*env*(0.05 if k%2==0 else 0.025),0.25+k*q/2)
rev=out.copy()
for dl,g in [(0.05,.2),(0.11,.15),(0.19,.1),(0.29,.06)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.2
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
