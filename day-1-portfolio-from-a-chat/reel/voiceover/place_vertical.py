import subprocess,numpy as np,wave
exec(open('mk.py').read().split("GAP=0.28")[0])
plan=[(n,mn,[c[:2] for c in cl]) for n,mn,cl in plan]
for p in plan:
    if p[0]=='S4': p[2][:]=[c if c!=(56.2,58.5) else ('skip',2.5) for c in p[2]]
    if p[0]=='S6': p[2][:]=[(75.68,76.8),('skip',0.13)]+p[2][1:]
    if p[0]=='S12': p[2].append((171.45,173.2))
for p in plan:
    if p[0]=='S11': p[2][:]=[c if c!=(133.8,135.7) else ('cut',0) for c in p[2]]
GAP=0.2; TOTAL=131.39; SR=48000
sig=np.zeros(int(TOTAL*SR)+SR*5,dtype=np.float32)
def raw(a2,b2):
    out=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{a2:.3f}','-t',f'{b2-a2:.3f}','-i','raw.m4a','-ar',str(SR),'-ac','1','-f','s16le','-'])
    return np.frombuffer(out,dtype=np.int16).astype(np.float32)/32768
def cutclip():
    p1=raw(133.75,134.372); p2=raw(134.43,135.82)
    f=int(0.015*SR); p1[:f]*=np.linspace(0,1,f); p2[-int(0.02*SR):]*=np.linspace(1,0,int(0.02*SR))
    j=int(0.008*SR); p1[-j:]*=np.linspace(1,0,j); p2[:j]*=np.linspace(0,1,j)
    return np.concatenate([p1,p2])
def clip(a,b):
    a2=max(0,a-0.05); b2=b+0.12
    out=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{a2:.3f}','-t',f'{b2-a2:.3f}','-i','raw.m4a','-ar',str(SR),'-ac','1','-f','s16le','-'])
    x=np.frombuffer(out,dtype=np.int16).astype(np.float32)/32768
    f=int(0.015*SR); x[:f]*=np.linspace(0,1,f); g=int(0.02*SR); x[-g:]*=np.linspace(1,0,g)
    return x
t=4.8
for n,mn,cl in plan:
    if n!='S1': t+=0.35
    if n=='S10': t+=2.06
    if n=='S9': t+=0.1
    for i,(a,b) in enumerate(cl):
        if a=='cut':
            x=cutclip(); s_=int(t*SR); sig[s_:s_+len(x)]+=x; t+=len(x)/SR+0.058+(GAP if i<len(cl)-1 else 0); continue
        if a=='skip':
            t+=b+(GAP if i<len(cl)-1 else 0); continue
        x=clip(a,b); s=int(t*SR); sig[s:s+len(x)]+=x; t+=len(x)/SR+(GAP if i<len(cl)-1 else 0)
print('vo end',t)
sig=sig[:int(TOTAL*SR)]
w=wave.open('vo6_raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sig,-1,1)*32767).astype(np.int16).tobytes()); w.close()
