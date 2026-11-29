# Silent Night (Gruber 1818, public domain) as soft music box + bells, 3/4
import numpy as np, wave, sys
SR=48000; bpm=96; q=60/bpm
def f(n):
    names={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
    return 440*2**((names[n[0]]+12*(int(n[-1])-4))/12)
mel=[('G5',1.5),('A5',.5),('G5',1),('E5',3),('G5',1.5),('A5',.5),('G5',1),('E5',3),
     ('D6',2),('D6',1),('B5',3),('C6',2),('C6',1),('G5',3),
     ('A5',2),('A5',1),('C6',1.5),('B5',.5),('A5',1),('G5',1.5),('A5',.5),('G5',1),('E5',3)]
bass=['C3','C3','C3','C3','G3','G3','C3','C3','F3','F3','C3','C3']
total=float(sys.argv[1])
out=np.zeros(int(SR*(total+3)))
def tone(fr,dur,amp,partials=((1,1),(2.0,.3),(3.0,.1),(5.4,.06)),decay=2.2):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.5)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.003)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.3
for n,b in mel: add(tone(f(n),1.8,0.30),t); t+=b*q
t=0.3
for n in bass:
    add(tone(f(n),3*q+0.8,0.15,partials=((1,1),(2,.25)),decay=1.2),t)
    add(tone(f(n)*1.5,q+0.6,0.05,partials=((1,1),),decay=2),t+q)
    add(tone(f(n)*2,q+0.6,0.05,partials=((1,1),),decay=2),t+2*q)
    t+=3*q
k=0
while k*3*q<total:
    add(tone(f('E6')*(1 if k%2 else 1.335),1.5,0.04,decay=3),0.3+k*3*q); k+=1
rev=out.copy()
for dl,g in [(0.07,.28),(0.13,.2),(0.21,.13),(0.33,.09),(0.5,.05)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*total)]
out/=np.abs(out).max()*1.25
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
pcm=(out*32767).astype(np.int16)
w=wave.open('/tmp/w/music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
