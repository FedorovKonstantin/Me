import numpy as np, soundfile as sf
SR=48000; DUR=35.5; N=int(SR*DUR); rng=np.random.default_rng(11)
voice=np.zeros(N); sfx=np.zeros(N)
def place(buf,sig,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); buf[i:j]+=sig[:j-i]*g
def env(n,a,d):
    t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s=(1-a)*v+a*s; y[i]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def tone(f0,f1,dur,a,d,h=.25):
    n=int(dur*SR); f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+h*np.sin(2*ph))*env(n,a,d)
def pat(dur=.09,fc=700):
    n=int(dur*SR); return lp(rng.standard_normal(n),fc)*env(n,.004,.022)*3
def rustle(dur=.3):
    n=int(dur*SR); x=hp(lp(rng.standard_normal(n),2500),500); return x*np.sin(np.linspace(0,np.pi,n))**2*.5

for name,t in [("h0",.15),("h1",2.0),("h2",3.98),("h3",8.4),("h4",13.1),("h5",16.3),("h6",20.6),("h8",25.4),("h9",26.25),("h10",26.95),("h11",27.65),("h12",30.5)]:
    a,sr=sf.read(f"tts/{name}.wav"); x=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
    place(voice,x/np.max(np.abs(x))*.72,t)

# HOOK: frozen tension - tiny ticks on each eye dart + soft "freeze" tink + plop when relaxing
place(sfx,tone(1900,1900,.25,.002,.06,0),.02,.06)
for k in range(1,9):
    tt=k*0.2273
    if tt<1.9: place(sfx,tone(1500 if k%2 else 1250,(1500 if k%2 else 1250)*.97,.08,.002,.018,0),tt,.05)
place(sfx,tone(330,220,.18,.005,.05),2.15,.12); place(sfx,pat(.12,500),2.2,.18)
# word appears: tiny sparkle
place(sfx,tone(1318,1318,.4,.003,.12,0),2.05,.035)
# weight shift 5.2-6.3 (meaning section)
place(sfx,rustle(.3),5.25,.10); place(sfx,pat(.1,550),5.5,.12); place(sfx,rustle(.3),5.65,.10); place(sfx,pat(.1,550),5.9,.12)
# dots thinking plinks
for tt,f in [(2.8,1100),(3.0,1220),(3.2,1340)]: place(sfx,tone(f,f,.12,.003,.03,0),tt,.04)
# 8-13 looks at blue door: suspense boop, step, reach, freeze ticks, pull back, step back
place(sfx,tone(520,430,.24,.012,.07),8.45,.14)
for tt in (9.6,9.85): place(sfx,pat(),tt,.2)
place(sfx,rustle(.25),10.0,.1)
for k in range(4): place(sfx,tone(900,900,.07,.002,.015,0),10.45+k*.22,.04)
n=int(.22*SR); place(sfx,hp(lp(rng.standard_normal(n),2200),300)*np.sin(np.linspace(0,np.pi,n))**2*.6,11.38,.13)
for tt in (11.75,12.0): place(sfx,pat(),tt,.18)
# 13-16 green door: boop up, step, reach, freeze, scratch, "?" plink, pull back, step back
place(sfx,tone(560,690,.24,.012,.07),13.2,.14)
for tt in (13.55,13.8): place(sfx,pat(),tt,.2)
for k in range(3): place(sfx,tone(980,980,.07,.002,.015,0),14.2+k*.17,.045)
for k in range(6):
    m=int(.05*SR); place(sfx,hp(lp(rng.standard_normal(m),3500),1200)*env(m,.004,.015),14.82+k*.075,.05)
place(sfx,tone(700,880,.2,.01,.06),14.9,.06)
n=int(.22*SR); place(sfx,hp(lp(rng.standard_normal(n),2200),300)*np.sin(np.linspace(0,np.pi,n))**2*.6,15.3,.13)
for tt in (15.6,15.85): place(sfx,pat(),tt,.18)
# 16-20 breath, waddle, door, chime
n=int(.9*SR); place(sfx,lp(rng.standard_normal(n),600)*np.sin(np.linspace(0,np.pi,n))**2,16.2,.05)
for tt in (17.08,17.28,17.48,17.68): place(sfx,pat(),tt,.2)
m=int(.03*SR); tt_=np.arange(m)/SR
place(sfx,(np.sin(2*np.pi*1800*tt_)+.5*rng.standard_normal(m))*env(m,.001,.006),17.6,.12)
n=int(1.1*SR); t=np.arange(n)/SR
f=145+65*np.sin(np.pi*t/1.1)+5*np.sin(2*np.pi*2.5*t); ph=2*np.pi*np.cumsum(f)/SR
saw=2*((ph/(2*np.pi))%1)-1; fric=.55+.45*np.abs(np.sin(2*np.pi*34*t+3*np.sin(2*np.pi*2*t)))
place(sfx,lp(hp(saw*fric,120),1500)*np.sin(np.pi*t/1.1)**1.5,17.65,.08)
place(sfx,lp(rng.standard_normal(n),850)*np.sin(np.pi*t/1.1)**2,17.65,.08)
def bell(f,dur=2.2):
    n=int(dur*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.4)+.12*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.25))*env(n,.004,.7)
for i,f in enumerate([659.25,783.99,1046.5]): place(sfx,bell(f),18.05+i*.11,.09)
place(sfx,tone(392,523,.15,.005,.05),18.9,.07)  # joy hop

# ending: scene slides up, envelope, example, recap
n=int(.5*SR); place(sfx,hp(lp(rng.standard_normal(n),1800),250)*np.sin(np.linspace(0,np.pi,n))**2*.5,20.1,.07)
place(sfx,tone(600,600,.2,.004,.06,.2),21.0,.06)
for tt,f in [(21.7,1100),(21.95,1220),(22.2,1340),(22.9,1100),(23.15,1220),(23.4,1340)]: place(sfx,tone(f,f,.12,.003,.03,0),tt,.035)
place(sfx,rustle(.35),24.0,.12); place(sfx,tone(784,1046,.18,.005,.06),24.25,.06)
n=int(.4*SR); place(sfx,hp(lp(rng.standard_normal(n),1500),200)*np.sin(np.linspace(0,np.pi,n))**2*.5,24.85,.06)
for tt,f in [(26.3,523.25),(27.0,659.25),(27.7,783.99)]: place(sfx,tone(f,f,.35,.004,.09,.3),tt,.08)
for i,f in enumerate([659.25,783.99,1046.5]): place(sfx,bell(f),28.25+i*.1,.06)
# soft CTA ending
n=int(.5*SR); place(sfx,hp(lp(rng.standard_normal(n),1500),200)*np.sin(np.linspace(0,np.pi,n))**2*.5,29.7,.05)
for tt in (30.3,30.5,30.7,30.9): place(sfx,pat(),tt,.16)
place(sfx,tone(523.25,523.25,.3,.004,.09,.3),31.15,.05)
place(sfx,tone(1318.5,1318.5,.4,.003,.12,0),32.3,.03)
for i,f in enumerate([523.25,659.25,783.99]): place(sfx,bell(f),34.0+i*.12,.055)
venv=lp(np.abs(voice),8); duck=1-.45*np.clip(venv/.15,0,1)
mix=voice+sfx*duck; mix=np.tanh(mix*1.05)/np.tanh(1.05)
f=int(.2*SR); mix[-f:]*=np.linspace(1,0,f)
print("peak",round(float(np.max(np.abs(mix))),3),"voice/sfx rms",round(float(np.sqrt(np.mean(voice[voice!=0]**2))),3),round(float(np.sqrt(np.mean(sfx[sfx!=0]**2))),3))
sf.write("tts/mixr3.wav",mix.astype(np.float32),SR)
