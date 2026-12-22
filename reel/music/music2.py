import numpy as np,wave
SR=48000; BPM=126; spb=60/BPM; T=130; N=int(T*SR); rng=np.random.default_rng(3)
def add(buf,x,t):
    s=int(t*SR)
    if s<0 or s>=len(buf): return
    e=min(len(buf),s+len(x)); buf[s:e]+=x[:e-s]
def mid(n): return 440*2**((n-69)/12)
def tt(d): return np.arange(int(d*SR))/SR
def lead(f,d):   # bright saw-ish synth pluck
    t=tt(d); x=sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,8))
    x=x+0.6*sum(np.sin(2*np.pi*f*1.006*h*t)/h for h in range(1,6))
    return x*np.exp(-t*5)*np.minimum(1,t*500)
def pluck(f,d):
    t=tt(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*np.minimum(1,t*400)
def bassn(f,d):
    t=tt(d); x=np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*4.5); return x*np.minimum(1,t*300)
def kick():
    t=tt(.3); ph=2*np.pi*(48*t+ 70*(1-np.exp(-t*35))/35); return np.sin(ph)*np.exp(-t*11)*1.2
def hat(o=False):
    t=tt(.22 if o else .06); n=rng.standard_normal(len(t)); n=np.diff(n,prepend=0); return n*np.exp(-t*(18 if o else 80))
def clap():
    t=tt(.2); n=rng.standard_normal(len(t)); return n*np.exp(-t*26)
def pad(fs,d):
    t=tt(d); x=sum(np.sin(2*np.pi*f*t)+np.sin(2*np.pi*f*1.005*t) for f in fs)/len(fs)
    return x*np.minimum(1,np.minimum(t*2,(d-t)*2))
def riser(d):
    t=tt(d); n=rng.standard_normal(len(t)); return n*(t/d)**2*np.sin(2*np.pi*(300+2500*(t/d))*t)*0.5
chords=[([57,60,64],45),([53,57,60],41),([48,52,55],36),([55,59,62],43)]
# hook in A minor pentatonic, 2 bars: (beat_offset(8ths), midi)
hook=[(0,81),(1,84),(2,88),(3,84),(4,81),(6,79),(7,81),(8,0)]
hook2=[(0,76),(1,79),(2,81),(3,79),(4,76),(5,74),(6,72),(7,74)]
kicks=np.zeros(N); drums=np.zeros(N); harm=np.zeros(N); bs=np.zeros(N); ld=np.zeros(N)
bars=int(T/(spb*4))+1
for b in range(bars):
    tb=b*4*spb; ch,root=chords[b%4]; ph=b//4  # phrase index
    full = b>=2
    for beat in range(4):
        t0=tb+beat*spb
        if full: add(kicks,kick(),t0)
        elif b==1 and beat>=2: add(kicks,kick(),t0)
        if beat in(1,3) and full: add(drums,clap()*.5,t0)
        add(drums,hat()*.16,t0+spb/2); 
        if full: add(drums,hat()*.09,t0+spb/4); add(drums,hat()*.09,t0+spb*.75)
        if full and beat==3 and b%4==3: add(drums,hat(True)*.25,t0+spb/2)
    if b%4==3: add(drums,riser(spb*4)*.4,tb)
    for i in range(8):
        n=ch[[0,1,2,1,2,1,2,0][i]]+12
        add(harm,pluck(mid(n),spb*.5)*.45,tb+i*spb/2)
    add(harm,pad([mid(n) for n in ch],4*spb)*.22,tb)
    for i in range(8):
        if i%2==1 or i==0: add(bs,bassn(mid(root),spb*.45)*.8,tb+i*spb/2)
    if b>=4:
        h=hook if b%2==0 else hook2
        for off,n in h:
            if n: add(ld,lead(mid(n),spb*.6)*.32,tb+ (off*spb/2) + (0 if b%2==0 else 0))
# sidechain pump from kicks
env=np.ones(N); 
for b in range(bars):
    for beat in range(4):
        s=int((b*4+beat)*spb*SR)
        if s>=N: continue
        L=int(.28*SR); e=min(N,s+L); env[s:e]=np.minimum(env[s:e],0.35+0.65*(np.arange(e-s)/L)**1.5)
m=kicks*.9+drums*.7+(harm+bs+ld)*env
fade=np.minimum(1,np.arange(N)/(SR*1.5))*np.minimum(1,(N-np.arange(N))/(SR*3))
m*=fade; m=np.tanh(m*1.3); m/=np.abs(m).max()
w=wave.open('music2.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*0.9*32767).astype(np.int16).tobytes()); w.close()
