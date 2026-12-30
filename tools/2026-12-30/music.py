# Original self-composed dreamy waltz for the 2026-12-30 unicorn reel (no existing melody):
# celesta lead + rolled harp arpeggios + soft sparkle, D major, 3/4, 84 bpm
import numpy as np, wave, sys
SR=48000; bpm=84; q=60/bpm
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0; OUT=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
SEMI={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
def f(n):
    s=SEMI[n[0]]+(1 if '#' in n else 0)+12*(int(n[-1])-4); return 440*2**(s/12)
out=np.zeros(int(SR*(DUR+4)))
def tone(fr,dur,amp,partials=((1,1),(2,.3),(3.98,.1),(6.03,.035)),decay=2.8):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.25)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.004)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
mel=[('F#5',2),('A5',1),('D6',2),('C#6',1),('B5',2),('A5',1),('F#5',3),
     ('G5',2),('B5',1),('E6',2),('D6',1),('C#6',2),('B5',1),('A5',3),
     ('F#5',2),('A5',1),('D6',2),('E6',1),('F#6',2),('E6',1),('D6',2),('B5',1),
     ('A5',2),('C#6',1),('E6',2),('C#6',1),('D6',6)]
st=0.12; t=st
for n,b in mel:
    if t>DUR: break
    add(tone(f(n),min(b*q*1.5,2.4),0.30),t); t+=b*q
chords=[['D3','A3','D4','F#4'],['G2','D3','G3','B3'],['E3','B3','E4','G4'],['A2','E3','A3','C#4'],
        ['D3','A3','D4','F#4'],['B2','F#3','B3','D4'],['A2','E3','A3','C#4'],['D3','A3','D4','F#4']]
t=st; k=0
while t<DUR:
    c=chords[(k//2)%len(chords)]
    for i,n in enumerate(c): add(tone(f(n),2.0,0.12,partials=((1,1),(2,.22),(3,.06)),decay=1.8),t+i*0.06)
    for b in (1,2): add(tone(f(c[2])*2,0.9,0.05,partials=((1,1),(2,.2)),decay=3),t+b*q)
    t+=3*q; k+=1
rng=np.random.default_rng(1230); t=st+q/2
while t<DUR:
    add(tone(rng.choice([2349,2794,2960,3520]),0.5,0.022,partials=((1,1),),decay=6),t); t+=q*rng.choice([1.5,2,3])
out=out[:int(SR*DUR)]; out/=np.abs(out).max()*1.3
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
L=out; R=np.roll(out,int(SR*0.015))*0.95
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L,R],1)*32767).astype(np.int16).tobytes()); w.close()
