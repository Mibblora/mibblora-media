# Original bouncy dino tune (self-composed, 2026-12-07): glockenspiel-like lead, plucked bass, toms + claps, G major, 124 bpm
import numpy as np, wave, sys
SR=48000; bpm=124; q=60/bpm
def f(n):
    names={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
    return 440*2**((names[n[0]]+12*(int(n[-1])-4))/12)
total=float(sys.argv[1]); out=np.zeros(int(SR*(total+3)))
def tone(fr,dur,amp,partials=((1,1),(2.76,.35),(5.4,.12)),decay=5):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.25)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.002)
def tom(fr,amp):
    t=np.arange(int(SR*0.25))/SR; ph=2*np.pi*np.cumsum(fr*(1+1.5*np.exp(-t*30)))/SR
    return amp*np.sin(ph)*np.exp(-t*14)
def clap(amp):
    t=np.arange(int(SR*0.08))/SR; return amp*np.random.default_rng(3).standard_normal(len(t))*np.exp(-t*60)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
phrase=[('G5',.5),('G5',.5),('B5',.5),('D6',.5),('B5',1),('G5',1),
        ('A5',.5),('A5',.5),('C6',.5),('A5',.5),('F5',.5),('A5',.5),('D5',1),
        ('G5',.5),('B5',.5),('D6',.5),('E6',.5),('D6',.5),('B5',.5),('G5',1),
        ('A5',.5),('F5',.5),('D5',.5),('F5',.5),('G5',1.5),(None,.5)]
phrase=[(n.replace('F','F#') if n else n,b) for n,b in phrase]
def f2(n):
    if n and '#' in n: return f(n.replace('#',''))*2**(1/12)
    return f(n)
st=0.15; t=st
while t<total:
    for n,b in phrase:
        if n: add(tone(f2(n),0.8,0.28),t)
        t+=b*q
bass=['G2','G2','D3','D3','G2','C3','D3','G2']
t=st;k=0
while t<total:
    r=bass[k%len(bass)]
    for o in (0,1.5,2,3):
        add(tone(f(r)*(1.5 if o==1.5 else 1),q*0.7,0.26,partials=((1,1),(2,.3)),decay=6),t+o*q)
    t+=4*q;k+=1
t=st;b=0
while t<total:
    add(tom(120 if b%2==0 else 160,0.22),t)
    if b%2==1: add(clap(0.06),t)
    t+=q;b+=1
out=out[:int(SR*total)]; out/=np.abs(out).max()*1.3
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
pcm=(out*32767).astype(np.int16)
w=wave.open('/tmp/w/music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
