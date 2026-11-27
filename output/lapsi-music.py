import numpy as np
SR=48000; DUR=35.5; N=int(SR*DUR); rng=np.random.default_rng(3)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s=(1-a)*v+a*s; y[i]=s
    return y
def put(buf,sig,t,g):
    i=int(t*SR)
    if i>=N: return
    j=min(N,i+len(sig)); buf[i:j]+=sig[:j-i]*g
def hz(n): return 440*2**((n-69)/12)
def marimba(f,dur=.7):
    n=int(dur*SR); t=np.arange(n)/SR; a=np.minimum(1,t/.003)
    return a*(np.sin(2*np.pi*f*t)*np.exp(-t/.32)+.28*np.sin(2*np.pi*4*f*t)*np.exp(-t/.05)+.08*np.sin(2*np.pi*9.9*f*t)*np.exp(-t/.02))
def pizz(f,dur=.55):
    p=int(SR/f); n=int(dur*SR); buf=lp(rng.standard_normal(p),2500); out=np.empty(n)
    for i in range(n):
        v=buf[i%p]; out[i]=v; buf[i%p]=.5*(v+buf[(i+1)%p])*.994
    t=np.arange(n)/SR; return lp(out,1400)*np.exp(-t/.25)*1.6
def pad(fs,dur,att=.6,rel=1.2):
    n=int(dur*SR); t=np.arange(n)/SR
    e=np.minimum(1,t/att)*np.clip((dur-t)/rel,0,1)
    return sum(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.004*t+1) for f in fs)*e/len(fs)

groove=np.zeros(N); melody=np.zeros(N); fx=np.zeros(N)
B=.625; T0=2.0; BAR=4*B
chords=[(48,[64,67,72]),(45,[64,69,72]),(41,[65,69,72]),(43,[62,67,71])]   # C Am F G
mel={0:[(0,76),(.5,79),(1,81),(1.5,79)], 2:[(0,81),(.5,79),(1,77),(1.5,76)]}
nbars=int((33.875-T0)/BAR)
for b in range(nbars):
    t=T0+b*BAR; root,ch=chords[b%4]
    put(groove,pizz(hz(root)),t,.9); put(groove,pizz(hz(root+7)),t+2*B,.7)
    for off in (1.5*B,3.5*B):
        for k,nn in enumerate(ch): put(groove,marimba(hz(nn),.45),t+off+k*.008,.33)
    sec_ok=(t<7.9) or (20.0<=t<29.0) or (t>=29.5)
    if sec_ok and b%4 in mel:
        for bt,nn in mel[b%4]: put(melody,marimba(hz(nn)),t+bt*B,.55)
# hook 0-2: sneaky tiptoe pizzicato
for i,nn in enumerate([48,55,48,55,50,55,51,55]): put(fx,pizz(hz(nn),.3),.08+i*.24,.55)
# door bloom: rising arpeggio + warm pad
for i,nn in enumerate([60,64,67,72,76,79]): put(fx,marimba(hz(nn),.9),17.62+i*.075,.45)
put(fx,pad([hz(48),hz(60),hz(64),hz(67),hz(71)],2.8,.5,1.4),17.9,.35)
# final chord with the CTA chime
put(fx,pad([hz(48),hz(55),hz(64),hz(67),hz(72)],1.6,.05,1.3),33.875,.32)
for nn in (60,64,67,72): put(fx,marimba(hz(nn),1.4),33.875,.4)

def auto(pts):
    xs=np.array([p[0] for p in pts]); ys=np.array([p[1] for p in pts])
    return np.interp(np.arange(N)/SR,xs,ys)
g=auto([(0,0),(2.0,0),(2.25,1),(10.3,1),(10.5,.12),(11.3,.12),(11.6,1),(14.05,1),(14.2,.12),(14.55,.12),(14.8,.75),(16.1,.75),(16.4,.25),(17.5,.25),(19.2,.25),(20.0,.9),(29.3,.9),(29.6,1.15),(33.8,1.15),(33.9,0),(35.5,0)])
music=groove*g+melody*g+fx*auto([(0,1),(35.5,1)])
fade=auto([(0,1),(34.6,1),(35.5,0)])
music=lp(music,6000)*fade
np.save('tts/music.npy',music.astype(np.float32)); print('ok', float(np.sqrt(np.mean(music**2))))
