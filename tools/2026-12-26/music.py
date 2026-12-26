# Original playful dino tune (self-composed, 2026-12-26 "New year, new adventures"): xylophone lead, plucky bass, woodblock + shaker, F major, 132 bpm
import numpy as np, wave, sys
SR=48000; bpm=132; q=60/bpm
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15.0; OUT=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
SEMI={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
def f(n):
    s=SEMI[n[0]]+(-1 if 'b' in n else 0)+12*(int(n[-1])-4); return 440*2**(s/12)
out=np.zeros(int(SR*(DUR+3)))
def tone(fr,dur,amp,partials=((1,1),(3.9,.25),(9.2,.06)),decay=7):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.3)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.002)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
phrase=[('C5',.5),('F5',.5),('A5',.5),('F5',.5),('C6',1),('A5',1),
        ('Bb5',.5),('A5',.5),('G5',.5),('E5',.5),('F5',.5),('G5',.5),('C5',1),
        ('D5',.5),('F5',.5),('Bb5',.5),('A5',.5),('G5',.5),('F5',.5),('A5',1),
        ('G5',.5),('E5',.5),('C5',.5),('E5',.5),('F5',1.5),(None,.5)]
st=0.12; t=st
while t<DUR:
    for n,b in phrase:
        if n: add(tone(f(n),0.7,0.27),t)
        t+=b*q
bass=['F2','F2','Bb2','C3','F2','D3','C3','F2']
t=st;k=0
while t<DUR:
    r=f(bass[k%len(bass)])
    for o,m in ((0,1),(1,1.5),(2,1),(3,2)):
        add(tone(r*m,q*0.6,0.22,partials=((1,1),(2,.25)),decay=8),t+o*q)
    t+=4*q;k+=1
rng=np.random.default_rng(1226); t=st; b=0
while t<DUR:
    n=int(SR*0.05); tt=np.arange(n)/SR
    add(0.09*np.sin(2*np.pi*(900 if b%2 else 1250)*tt)*np.exp(-tt*90),t)  # woodblock
    m=int(SR*0.06); add(0.025*rng.standard_normal(m)*np.exp(-np.arange(m)/SR*70),t+q/2)  # shaker
    t+=q; b+=1
out=out[:int(SR*DUR)]; out/=np.abs(out).max()*1.3
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
L=out; R=np.roll(out,int(SR*0.012))*0.95
st2=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st2.tobytes()); w.close()
