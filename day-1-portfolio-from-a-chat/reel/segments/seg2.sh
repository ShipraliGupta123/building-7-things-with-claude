#!/bin/bash
# usage: seg.sh src start dur speed name caption barfrac
cd "$HOME/mnt/Recordings"
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
od=$(python3 -c "print($3/$4)"); fo=$(python3 -c "print(round($3/$4-0.2,3))")
BW=""; BV=""
if [ -n "$7" ]; then
 w=$(python3 -c "print(int(1720*$7))"); v=$(python3 -c "print(int(960*$7))")
 BW=",drawbox=x=100:y=112:w=1720:h=6:color=white@0.2:t=fill,drawbox=x=100:y=112:w=$w:h=6:color=0x7fffa8:t=fill"
 BV=",drawbox=x=60:y=700:w=960:h=6:color=white@0.2:t=fill,drawbox=x=60:y=700:w=$v:h=6:color=0x7fffa8:t=fill"
fi
ffmpeg -y -v error -ss $2 -t $3 -i "$1" -filter_complex "[0:v]setpts=PTS/$4,fps=30,split=2[a][b];[a]scale=1920:-2:flags=lanczos,pad=1920:1080:0:(1080-ih)/2:color=0x07120f,drawtext=fontfile=$F:text='$6':x=(w-text_w)/2:y=44:fontsize=46:fontcolor=white$BW,format=yuv420p[w];[b]scale=1080:-2:flags=lanczos,pad=1080:1920:0:(1920-ih)/2:color=0x07120f,drawtext=fontfile=$F:text='$6':x=(w-text_w)/2:y=620:fontsize=48:fontcolor=white$BV,format=yuv420p[v]" -map "[w]" -an -c:v libx264 -preset veryfast -crf 20 Day1-cut/v3/wide/$5.mp4 -map "[v]" -an -c:v libx264 -preset veryfast -crf 20 Day1-cut/v3/vert/$5.mp4
