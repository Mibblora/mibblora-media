# "The First Noel" (traditional English carol, public domain), newly synthesized: soft music box + warm bass + tiny star-bell shimmer, 3/4, D major
import numpy as np, wave, sys
SR=48000; bpm=104; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0
N={'D3':146.83,'A2':110.0,'G2':98.0,'F#3':185.0,'D4':293.66,'E4':329.63,'F#4':369.99,'G4':392.0,'A4':440.0,'B4':493.88,'C#5':554.37,'D5':587.33}
l1=[('F#4',.5),('E4',.5),('D4',1.5),('E4',.5),('F#4',.5),('G4',.5),('A4',2),('B4',.5),('C#5',.5),
    ('D5',1),('C#5',1),('B4',1),('A4',2)]
l2=[('B4',.5),('C#5',.5),('D5',1),('C#5',1),('B4',1),('A4',1),('B4',1),('C#5',1),('D5',1),('A4',1),('G4',1),('F#4',2)]
mel=(l1+l2)*2
bass=['D3','A2','G2','D3','D3','A2','G2','D3','G2','A2','D3','A2']*2
out=np.zeros(int(SR*(DUR+10)))
def tone(f,dur,amp,partials=((1,1),(3,.2),(5.4,.05)),decay=2.6):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.3)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.25
for n,b in mel:
    add(tone(N[n]*2,b*q+1.4,0.24),t); t+=b*q
t=0.25+q
for n in bass:
    add(tone(N[n],3*q+0.6,0.12,partials=((1,1),(2,.25)),decay=0.9),t); t+=3*q
rng=np.random.default_rng(1220)
t=0.25
while t<DUR:
    f=rng.choice([2349.3,2793.8,3136.0,3520.0]); add(tone(f,.6,0.035,partials=((1,1),),decay=6),t+rng.uniform(0,3*q)); t+=3*q
rev=out.copy()
for dl,g in [(0.06,.24),(0.13,.16),(0.22,.1),(0.35,.06),(0.52,.03)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
