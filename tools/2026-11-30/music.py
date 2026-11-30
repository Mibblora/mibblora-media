# Original playful dino tune (self-composed): marimba-like plucks, bouncy bass, light woodblock + shaker, 4/4
import numpy as np, wave, sys
SR=48000; bpm=116; q=60/bpm
def f(n):
    names={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
    return 440*2**((names[n[0]]+12*(int(n[-1])-4))/12)
total=float(sys.argv[1]); out=np.zeros(int(SR*(total+3)))
def tone(fr,dur,amp,partials=((1,1),(4.0,.25),(9.8,.06)),decay=6):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.35)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.002)
def noise(dur,amp,decay):
    t=np.arange(int(SR*dur))/SR; return amp*np.random.default_rng(7).standard_normal(len(t))*np.exp(-t*decay)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
phrase=[('C5',.5),('E5',.5),('G5',.5),('E5',.5),('A5',1),('G5',1),
        ('F5',.5),('A5',.5),('G5',.5),('E5',.5),('D5',1.5),(None,.5),
        ('C5',.5),('E5',.5),('G5',.5),('C6',.5),('B5',.5),('A5',.5),('G5',1),
        ('F5',.5),('D5',.5),('E5',.5),('D5',.5),('C5',1.5),(None,.5)]
chords=['C3','F3','C3','G3','C3','F3','G3','C3']
st=0.15; t=st
while t<total:
    for n,b in phrase:
        if n: add(tone(f(n),0.9,0.32),t)
        t+=b*q
t=st; k=0
while t<total:
    r=chords[k%len(chords)]
    add(tone(f(r),q*1.6,0.30,partials=((1,1),(2,.4)),decay=3.5),t)
    add(tone(f(r)*1.5,q*1.2,0.18,partials=((1,1),(2,.3)),decay=4),t+2*q)
    t+=4*q; k+=1
t=st; b=0
while t<total:
    add(tone(1500 if b%2 else 1100,0.08,0.10,partials=((1,1),),decay=60),t)
    add(noise(0.05,0.035,90),t+q/2)
    t+=q; b+=1
out=out[:int(SR*total)]; out/=np.abs(out).max()*1.3
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
pcm=(out*32767).astype(np.int16)
w=wave.open('/tmp/w/music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
