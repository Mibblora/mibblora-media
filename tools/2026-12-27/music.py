# Auld Lang Syne (traditional Scottish melody, public domain), newly synthesized for 2026-12-27 unicorn reel:
# dreamy celesta lead + rolled harp chords + soft sparkle shimmer, F major, 92 bpm
import numpy as np, wave, sys
SR=48000; bpm=92; q=60/bpm
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0; OUT=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
SEMI={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
def f(n):
    s=SEMI[n[0]]+(-1 if 'b' in n else 0)+12*(int(n[-1])-4); return 440*2**(s/12)
out=np.zeros(int(SR*(DUR+4)))
def tone(fr,dur,amp,partials=((1,1),(2,.35),(4.01,.12),(6.02,.04)),decay=3.2):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.25)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.004)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
mel=[('C5',1),('F5',1.5),('F5',.5),('F5',1),('A5',1),('G5',1.5),('F5',.5),('G5',1),('A5',.5),('G5',.5),
     ('F5',1.5),('F5',.5),('A5',1),('C6',1),('D6',3),
     ('D6',1),('C6',1.5),('A5',.5),('A5',1),('F5',1),('G5',1.5),('F5',.5),('G5',1),('A5',.5),('G5',.5),
     ('F5',1.5),('D5',.5),('D5',1),('C5',1),('F5',3)]
st=0.15; t=st
for n,b in mel:
    add(tone(f(n),min(b*q*1.6,2.2),0.30),t); t+=b*q
# harp: rolled chords each bar (bar starts after 1-beat pickup)
chords=[['F3','A3','C4','F4'],['C3','G3','Bb3','E4'],['F3','A3','C4','F4'],['Bb2','F3','Bb3','D4'],
        ['F3','A3','C4','F4'],['C3','G3','Bb3','E4'],['D3','A3','D4','F4'],['F3','A3','C4','F4']]
t=st+q; k=0
while t<DUR:
    for i,n in enumerate(chords[k%len(chords)]):
        add(tone(f(n),2.4,0.13,partials=((1,1),(2,.2),(3,.07)),decay=1.6),t+i*0.07)
        add(tone(f(n),1.6,0.07,partials=((1,1),(2,.2)),decay=2.2),t+2*q+i*0.07)
    t+=4*q; k+=1
rng=np.random.default_rng(1227); t=st
while t<DUR:  # sparkle shimmer
    add(tone(rng.choice([2093,2349,2637,3136]),0.5,0.025,partials=((1,1),),decay=6),t); t+=q*rng.choice([1,1.5,2])
out=out[:int(SR*DUR)]; out/=np.abs(out).max()*1.3
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
L=out; R=np.roll(out,int(SR*0.015))*0.95
st2=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st2.tobytes()); w.close()
