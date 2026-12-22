import subprocess,os
RAW='raw.m4a'
# (section_name, min_start_on_video_timeline, [(src_a,src_b),...])
plan=[
('S1',4.8,[(2.3,4.8),(5.4,8.9),(10.3,14.1),(14.6,16.9),(20.7,26.4)]),
('S2',30.3,[(27.0,28.5),(32.0,35.7),(36.4,38.0)]),
('S3',42.6,[(39.2,42.4)]),
('S4',48.6,[(43.3,47.4),(48.0,51.3),(56.2,58.5),(62.6,67.0),(67.7,68.8),(69.4,70.8)]),
('S6',67.0,[(75.8,77.25),(80.0,83.6)]),
('S7',76.5,[(88.4,94.15),(102.6,107.1),(109.8,113.1)]),
('S8',89.0,[(115.1,119.2)]),
('S9',97.6,[(120.3,122.9)]),
('S10',106.3,[(124.4,126.9),(128.4,130.7)]),
('S11',114.0,[(131.4,133.1),(133.8,135.7,119.5),(136.8,146.35,122.6),(150.3,153.9,136.6)]),
('S12',148.6,[(157.3,158.4),(159.6,160.1),(162.6,164.9),(165.6,167.0),(167.4,169.1),(169.8,171.3,164.6)]),
('S13',168.6,[(183.25,186.0),(186.6,187.3),(189.9,191.4)]),
]
GAP=0.28; TOTAL=176.8
os.makedirs('c',exist_ok=True)
inputs=[];fc=[];labels=[];n=0;cur=0.0;log=[]
for name,mn,clips in plan:
    t=max(mn,cur+0.45)
    for i,cl in enumerate(clips):
        a,b=cl[0],cl[1]
        if len(cl)>2: t=max(t,cl[2])
        a2=max(0,a-0.05); b2=b+0.12; d=b2-a2
        fc.append(f"[0:a]atrim={a2:.3f}:{b2:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-0.02:.3f}:d=0.02,adelay={int(t*1000)}|{int(t*1000)}[c{n}]")
        labels.append(f"[c{n}]"); log.append((name,i,round(t,2),round(t+d,2)))
        t+=d+(GAP if i<len(clips)-1 else 0); n+=1
    cur=t
print('last end',cur)
for l in log: print(l)
fc.append(''.join(labels)+f"amix=inputs={n}:normalize=0:dropout_transition=0,apad=whole_dur={TOTAL},atrim=0:{TOTAL}[m]")
# cleanup chain
fc.append("[m]highpass=f=85,afftdn=nr=14:nf=-42:tn=1,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1:g=2.0,equalizer=f=8000:t=h:w=0.7:g=1.0,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=4,alimiter=limit=0.9[v]")
cmd=['ffmpeg','-y','-v','error','-i',RAW,'-filter_complex',';'.join(fc),'-map','[v]','-ar','48000','-ac','1','vo_clean.wav']
subprocess.check_call(cmd)
