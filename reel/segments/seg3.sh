#!/bin/bash
# usage: seg3.sh src start dur speed name barfrac cx cw   (vertical only, filled layout)
cd "$HOME/mnt/Recordings"
v=$(python3 -c "print(int(960*$6))")
ffmpeg -y -v error -ss $2 -t $3 -i "$1" -filter_complex "[0:v]setpts=PTS/$4,fps=30,split=3[a][b][c];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:3,eq=brightness=-0.3:saturation=0.8[bg];[b]scale=1080:-2:flags=lanczos[st];[c]crop=$8:1250:$7:190,scale=1080:-2:flags=lanczos,drawbox=x=0:y=0:w=iw:h=3:color=0x7fffa8@0.6:t=fill[pn];[bg][st]overlay=0:290[t1];[t1][pn]overlay=0:790+(1038-h)/2,drawbox=x=60:y=764:w=960:h=6:color=white@0.2:t=fill,drawbox=x=60:y=764:w=$v:h=6:color=0x7fffa8:t=fill,format=yuv420p[v]" -map "[v]" -an -c:v libx264 -preset veryfast -crf 20 Day1-cut/v3/vert/$5.mp4
