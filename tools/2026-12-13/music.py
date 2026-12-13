# "Away in a Manger" (Cradle Song, W. J. Kirkpatrick 1895, public domain), newly synthesized for the unicorn book (3rd Advent Sunday):
# dreamy celesta melody + soft plucked harp arpeggios + shimmer, 3/4, F major
import numpy as np, wave, sys
SR=48000; bpm=100; q=60/bpm; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 17.0
N={'C4':261.63,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.0,'A4':440.0,'Bb4':466.16,'C5':523.25,'D5':587.33,
   'F3':174.61,'G3':196.0,'A3':220.0,'Bb3':233.08,'C3':130.81,'E3':164.81,'D3':146.83}
mel=[('C5',1),('C5',1),('Bb4',1),('A4',1),('A4',1),('G4',1),('F4',1),('F4',1),('E4',1),('D4',1),('C4',2),('C4',1),
     ('C4',1),('D4',1),('C4',1),('C4',1),('G4',1),('E4',1),('D4',1),('C4',1),('F4',1),('A4',2),('C5',1),
     ('C5',1),('Bb4',1),('A4',1),('A4',1),('G4',1),('F4',1),('F4',1),('E4',1),('D4',1),('C4',3)]
chords=[['F3','A3','C4'],['F3','A3','C4'],['Bb3','D4','F4'],['F3','A3','C4'],['C3','E3','G3'],['C3','E3','G3'],['G3','Bb3','C4'],['F3','A3','C4'],
        ['F3','A3','C4'],['F3','A3','C4'],['Bb3','D4','F4'],['F3','A3','C4'],['C3','E3','G3'],['F3','A3','C4']]
out=np.zeros(int(SR*(DUR+5)))
def tone(f,dur,amp,partials,decay):
    t=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*decay*(1+m*.3)) for m,a in partials)
    return amp*s*np.minimum(1,t/0.004)
def add(sig,st):
    i=int(st*SR); j=min(len(out),i+len(sig))
    if 0<=i<len(out): out[i:j]+=sig[:j-i]
CEL=((1,1),(4,.22),(8,.04)); HARP=((1,1),(2,.5),(3,.2),(4,.08))
t=0.3+q
for n,b in mel:
    if t>DUR: break
    add(tone(N[n]*2,b*q+1.6,0.24,CEL,1.6),t); t+=b*q
t=0.3
for ch in chords:
    if t>DUR: break
    for k,n in enumerate(ch+ch[1:2]):   # gentle harp arpeggio, 4 notes across one 3/4 bar
        add(tone(N[n],2.0,0.09,HARP,1.3),t+k*q*0.75)
    t+=3*q
rng=np.random.default_rng(1213)          # sparkle shimmer
for k in range(int(DUR*1.5)):
    add(tone(rng.choice([2093.0,2349.3,2637.0,3136.0]),0.8,0.025,((1,1),),5),rng.uniform(0.3,DUR))
rev=out.copy()
for dl,g in [(0.06,.25),(0.13,.18),(0.23,.12),(0.37,.08),(0.55,.05)]:
    i=int(dl*SR); rev[i:]+=out[:-i]*g
out=rev[:int(SR*DUR)]; out/=np.abs(out).max()*1.25
fade=int(SR*1.5); out[-fade:]*=np.linspace(1,0,fade)
st=np.repeat((out*32767).astype(np.int16)[:,None],2,1)
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
