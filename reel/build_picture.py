import subprocess,sys
k=sys.argv[1]; T=0.4
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
names=[['m2','pre','click'],'begin','q1','q2','q3','q4',['q5a','q5b'],['q6a','q6b'],['q7a','q7b'],'q8',['build','reveal','hold'],['tweakA','tweakB','tweakC','end']] if k=='vert' else [['m2','click','click2'],'begin','q1','q2','q3','q4','q5','q6','q7','q8',['build','reveal','hold'],['tweakA','tweakB','tweakC','end']]
groups=[['@intro']]+[g if isinstance(g,list) else [g] for g in names]+[['@outro']]
inputs=[];fc=[];lens=[]
def path(n): return f'f/{k}/{n[1:]}.mp4' if n.startswith('@') else (f'{k}/p_{n}.mp4' if k=='vert' else f'{k}/v8_{n}.mp4')
idx=0
for gi,g in enumerate(groups):
    ids=[]
    for n in g:
        inputs.append(path(n)); ids.append(idx); idx+=1
    L=sum(dur(inputs[i]) for i in ids); lens.append(L)
    if len(ids)>1: fc.append(''.join(f'[{i}:v]' for i in ids)+f'concat=n={len(ids)}:v=1:a=0,fps=30,settb=AVTB,setsar=1,format=yuv420p[g{gi}]')
    else: fc.append(f'[{ids[0]}:v]fps=30,settb=AVTB,setsar=1,format=yuv420p[g{gi}]')
cur='g0'; D=lens[0]; starts=[0.0]
for gi in range(1,len(groups)):
    off=D-T; fc.append(f'[{cur}][g{gi}]xfade=transition=fade:duration={T}:offset={off:.3f}[x{gi}]'); cur=f'x{gi}'; starts.append(off); D=D+lens[gi]-T

caps={1:[("One chat,","one portfolio",dur(path('m2'))),("Make","your own",None)],2:[("Hit","Begin",None)],
3:[("1/8","who are you?",None)],4:[("2/8","your tools",None)],5:[("3/8","how it feels",None)],6:[("4/8","colour mood",None)],
7:[("5/8","sites you admire",None)],8:[("6/8","your story",None)],9:[("7/8","your best work",None)],10:[("8/8","reach you",None)],
11:[("Building","your site",3.0),("Here","it is",None)],12:[("Tweak","in one line",13.5),("Your turn,","build yours",None)]}
from PIL import ImageFont
FI='CrimsonText-SemiBoldItalic.ttf'
IS=58 if k=='wide' else 68
fi=ImageFont.truetype(FI,IS)
Y=18 if k=='wide' else 26
chain=[]
for gi,items in caps.items():
    gs=starts[gi]+T; ge=(starts[gi+1] if gi+1<len(starts) else D)
    t0=gs
    for j,(hv,it,d) in enumerate(items):
        a=t0; b=(t0+d) if d else ge-0.05
        txt=hv+' '+it
        en=f"enable='between(t,{a:.2f},{b:.2f})'"
        yy=f"y='{Y}+if(lt(t,{a:.2f}+0.2),(1-(t-{a:.2f})/0.2)*16,0)'"
        chain.append(f"drawtext=fontfile={FI}:text='{txt}':x=(w-text_w)/2:{yy}:fontsize={IS}:fontcolor=0x1b1410:box=1:boxcolor=0xF6EBDD:boxborderw={14 if k=='wide' else 18}:{en}")
        t0=b
fc.append(f'[{cur}]'+','.join(chain)+'[vout]'); cur='vout'

tot=D; ostart=tot-lens[-1]
oi=idx-1
fc.append(f'[0:a]apad=whole_dur={tot:.3f}[a1];[{oi}:a]adelay={int(ostart*1000)}|{int(ostart*1000)},apad=whole_dur={tot:.3f}[a2];[a1][a2]amix=inputs=2:normalize=0,atrim=0:{tot:.3f}[aout]')
cmd=['ffmpeg','-y','-v','error']
for p in inputs: cmd+=['-i',p]
cmd+=['-filter_complex',';'.join(fc),'-map',f'[{cur}]','-map','[aout]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',f'../Day1-screen-cut-v22-{"wide-16x9" if k=="wide" else "vertical-9x16"}.mp4']
print('total',tot); subprocess.check_call(cmd)
