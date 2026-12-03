import numpy as np, wave
from timemap import A, TOTAL
import wave as _w
SR=48000; DUR=TOTAL; N=int(SR*DUR); rng=np.random.default_rng(3)
mix=np.zeros(N); music=np.zeros(N)
def fo_(t):
    for (o0,v0),(o1,v1) in zip(A,A[1:]):
        if t<=o1: return v0+(v1-v0)*(t-o0)/max(o1-o0,1e-6)
    return A[-1][1]
def add(buf,sig,t,g=1.0,raw=False):
    if not raw: t=fo_(t)
    o=int(t*SR); n=min(len(sig),N-o)
    if n>0: buf[o:o+n]+=sig[:n]*g
def env(n,a=0.005,r=0.05):
    e=np.ones(n); A=int(a*SR);R=int(r*SR)
    if A: e[:A]=np.linspace(0,1,A)
    if R: e[-R:]*=np.linspace(1,0,R)
    return e
def onepole(x,a):  # simple lowpass
    y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
# --- pencil scribble: bandpassed noise with stroke-rate AM
def scribble(d):
    n=int(d*SR); x=rng.standard_normal(n)
    hp=x-onepole(x,0.08); bp=onepole(hp,0.5)
    t=np.arange(n)/SR; am=0.55+0.45*np.abs(np.sin(2*np.pi*(5.5+rng.random()*2)*t+rng.random()*3))
    return bp*am*env(n,0.03,0.08)
def pop():
    n=int(.09*SR); t=np.arange(n)/SR; f=900-650*t/.09
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*38)
def click():
    n=int(.05*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)*np.exp(-t*160)
    return onepole(x,0.35)*1.6+np.sin(2*np.pi*180*t)*np.exp(-t*70)*0.8
def whoosh(d=0.6):
    n=int(d*SR); x=rng.standard_normal(n); t=np.linspace(0,1,n)
    sw=np.sin(np.pi*t)**2
    y=np.zeros(n); s=0.0; a=0.02+0.25*sw
    for i in range(n): s+=a[i]*(x[i]-s); y[i]=s
    return y*sw*2.2
def tick():
    n=int(.04*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*2100*t)*np.exp(-t*120)
def ding():
    n=int(1.2*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*1318.5*t)+.5*np.sin(2*np.pi*2637*t)+.25*np.sin(2*np.pi*1975.5*t))*np.exp(-t*4.5)*env(n,.003,.05)
for s,d in [(0.15,.9),(0.3,1.0),(0.95,.7),(1.95,.75),(2.6,.55),(4.0,.5),(4.05,.8),(4.35,.8),(6.1,.6),(6.6,.55),(7.8,.95),(8.15,.5),
            (12.0,.6),(12.3,.85),(14.6,.6),(16.2,.9),(17.1,.55),(17.55,.6),(18.75,.55),(19.15,.45)]:
    add(mix,scribble(d),s,0.10)
add(mix,click(),1.55,0.28)
for t in [3.0,5.05,5.9,8.0,8.15,8.3,8.45,13.35,14.5,16.85,19.3,19.45]: add(mix,pop(),t,0.2)
for t in [3.4,7.2,11.5,15.65,18.25]: add(mix,whoosh(0.75),t,0.28)
for t in [12.9,14.95]: add(mix,whoosh(0.5),t,0.18)
for t in [8.62,9.55,10.55,11.45]: add(mix,tick(),t,0.25)
add(mix,ding(),14.2,0.18); add(mix,ding(),19.5,0.22)
# --- music bed: Karplus-Strong plucks, 100 bpm, C G Am F
def pluck(freq,d=1.2):
    n=int(d*SR); p=int(SR/freq); buf=rng.uniform(-1,1,p); out=np.empty(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.996*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*env(n,.002,.2)
def hz(m): return 440*2**((m-69)/12)
chords=[[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]; bass=[36,43,45,41]
beat=60/100; t=0.0; k=0
cache={}
while t<DUR:
    ch=chords[(k//8)%4]; note=ch[[0,1,2,3,2,1,2,3][k%8]]
    if note not in cache: cache[note]=pluck(hz(note))
    add(music,cache[note],t,0.5 if k%2==0 else 0.35,raw=True)
    if k%8==0:
        b=bass[(k//8)%4]; n=int(beat*4*SR); tt=np.arange(n)/SR
        add(music,np.sin(2*np.pi*hz(b)*tt)*np.exp(-tt*0.9)*env(n,.01,.3),t,0.5,raw=True)
    t+=beat/2; k+=1
music=onepole(music,0.35)
music*=np.clip(np.linspace(0,1,N)*8,0,1)  # fade in
fo=int(1.2*SR); music[-fo:]*=np.linspace(1,0,fo)
music*=0.022/np.sqrt(np.mean(music**2)+1e-12)
with _w.open('voice_t.wav') as w: v=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)/32768.0
v=v*10**(-2.49/20)
voice=np.zeros(N); n=min(len(v),N); voice[:n]=v[:n]
out=voice+mix*0.3+music
fo=int(.05*SR); out[-fo:]*=np.linspace(1,0,fo)
pk=np.max(np.abs(out)); g=min(1.0,0.84/pk); out*=g; print('gain',g)
pcm=(out*32767).astype(np.int16)
with wave.open('sound2.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
print('peak',pk)
print('voice pk',np.max(np.abs(voice)),'mix pk',np.max(np.abs(mix*0.55)),'music pk',np.max(np.abs(music)))
i=np.argmax(np.abs(voice+mix*0.55+music)); print('sum peak at',i/SR)
