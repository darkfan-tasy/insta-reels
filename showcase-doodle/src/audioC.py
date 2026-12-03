import numpy as np, wave
SR=48000; DUR=8.0; N=int(SR*DUR); rng=np.random.default_rng(5)
out=np.zeros(N); mus=np.zeros(N)
def add(b,sig,t,g):
    o=int(t*SR); n=min(len(sig),N-o); b[o:o+n]+=sig[:n]*g
def lp(x,a):
    y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def fade(x,a=.003,r=.03):
    A=int(a*SR);R=int(r*SR); x=x.copy(); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
def step():
    n=int(.07*SR); t=np.arange(n)/SR; return fade(lp(rng.standard_normal(n),.15)*np.exp(-t*60)*2+np.sin(2*np.pi*110*t)*np.exp(-t*50))
def knock():
    n=int(.12*SR); t=np.arange(n)/SR; return fade(np.sin(2*np.pi*190*t)*np.exp(-t*45)+lp(rng.standard_normal(n),.3)*np.exp(-t*90)*.8)
def boing(f0=220,f1=520,d=.35):
    n=int(d*SR); t=np.arange(n)/SR; f=f0+(f1-f0)*(t/d)+25*np.sin(2*np.pi*14*t); return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7))
def ding():
    n=int(1.0*SR); t=np.arange(n)/SR
    return fade((np.sin(2*np.pi*1046.5*t)+.6*np.sin(2*np.pi*1568*t)+.3*np.sin(2*np.pi*2093*t))*np.exp(-t*5))
def whoosh(d=.45):
    n=int(d*SR); x=rng.standard_normal(n); tt=np.linspace(0,1,n); sw=np.sin(np.pi*tt)**2
    y=np.zeros(n); s=0.0; a=.02+.25*sw
    for i in range(n): s+=a[i]*(x[i]-s); y[i]=s
    return fade(y*sw*2)
def pop():
    n=int(.08*SR); t=np.arange(n)/SR; f=1200-800*t/.08; return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*40))
def sparkle():
    n=int(.9*SR); y=np.zeros(n)
    for k in range(14):
        o=int(rng.random()*.7*SR); m=int(.08*SR); t=np.arange(m)/SR; f=2000+rng.random()*2500
        y[o:o+m]+=np.sin(2*np.pi*f*t)*np.exp(-t*50)
    return fade(y)
st=2.0/8
for i in range(8): add(out,step(),0.3+i*st+st*0.5,.35)
for i in range(6): add(out,step(),6.1+i*(1.6/6)+0.13,.3)
for t in [0.1]: add(out,pop(),t,.3)
for t in [2.58,2.83]: add(out,knock(),t,.8)
add(out,pop(),2.45,.3)
add(out,boing(180,600,.4),3.25,.45)
add(out,ding(),3.75,.35)
add(out,whoosh(),4.2,.5)
add(out,pop(),4.75,.35)
add(out,boing(300,700,.3),4.9,.35); add(out,boing(320,760,.3),5.35,.35)
add(out,sparkle(),4.9,.25)
add(out,whoosh(.4),5.9,.25)
add(out,pop(),7.2,.3)
# music: pluck arpeggio
def pluck(fr,d=1.0):
    n=int(d*SR); p=int(SR/fr); buf=rng.uniform(-1,1,p); o=np.empty(n)
    for i in range(n): o[i]=buf[i%p]; buf[i%p]=.996*.5*(buf[i%p]+buf[(i+1)%p])
    return fade(o,.002,.2)
hz=lambda m:440*2**((m-69)/12)
ch=[[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]; beat=60/120; t=0; k=0; cache={}
while t<DUR:
    nt=ch[(k//8)%4][[0,1,2,3,2,1,2,3][k%8]]+12
    if nt not in cache: cache[nt]=pluck(hz(nt))
    add(mus,cache[nt],t,.5 if k%2==0 else .3); t+=beat/2; k+=1
mus=lp(mus,.4); mus*=np.clip(np.linspace(0,1,N)*10,0,1); fo=int(.8*SR); mus[-fo:]*=np.linspace(1,0,fo)
mus*=0.05/np.sqrt(np.mean(mus**2))
o=out+mus; fo=int(.05*SR); o[-fo:]*=np.linspace(1,0,fo); o*=0.7/np.max(np.abs(o))
with wave.open('soundC.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes())
