# O Christmas Tree (O Tannenbaum, traditional, public domain), newly synthesized celesta + soft bells + sleigh shaker, 3/4
import numpy as np, wave, sys
SR=48000; bpm=104; q=60/bpm
def f(n):
    names={'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}
    return 440*2**((names[n[0]]+12*(int(n[-1])-4))/12)
phrase=[('G5',1),('C6',.75),('C6',.25),('C6',1),('D6',1),('E6',.75),('E6',.25),('E6',1.5),('E6',.5),
        ('D6',.5),('E6',.5),('F6',1),('B5',1),('D6',1),('C6',2)]
mel=phrase+phrase
bass=['C3','C3','G2','C3']*3
total=float(sys.argv[1])
out=np.zeros(int(SR*(total+4)))
rng=np.random.default_rng(6)
def tone(fr,dur,amp,partials=((1,1),(4.0,.18),(2.0,.12),(6.3,.04)),decay=2.6):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*fr*m*t)*np.exp(-t*decay*(1+m*.4)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.002)
def shaker(amp):
    n=int(SR*0.09); t=np.arange(n)/SR
    return amp*rng.standard_normal(n)*np.exp(-t*45)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if i<len(out): out[i:j]+=sig[:j-i]
t=0.25
for n,b in mel: add(tone(f(n),1.6,0.30),t); t+=b*q
# pickup offset: bars start after the first beat
t=0.25+q
for n in bass:
    add(tone(f(n),3*q+0.6,0.16,partials=((1,1),(2,.3)),decay=1.3),t)
    add(tone(f(n)*2.5 if False else f(n)*2,q+0.4,0.05,partials=((1,1),),decay=2.4),t+q)
    add(tone(f(n)*3,q+0.4,0.04,partials=((1,1),),decay=2.4),t+2*q)
    t+=3*q
k=0
while 0.25+q+k*q<total:
    # high-passed noise as sleigh shaker on every beat, accent on 1
    add(shaker(0.05 if k%3==0 else 0.025),0.25+q+k*q); k+=1
k=0
while 0.25+q+k*6*q<total:
    add(tone(f('G6'),1.4,0.035,decay=3),0.25+q+k*6*q); k+=1
# simple high-pass on the whole mix to keep shaker crisp is skipped; light reverb
rev=out.copy()
for dl,g in [(0.06,.26),(0.11,.19),(0.19,.13),(0.31,.08),(0.47,.05)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*total)]
out/=np.abs(out).max()*1.25
fd=int(SR*1.5); out[-fd:]*=np.linspace(1,0,fd)
pcm=(out*32767).astype(np.int16)
w=wave.open('/tmp/w/music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
