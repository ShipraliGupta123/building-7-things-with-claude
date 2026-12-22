#!/bin/bash
# usage: seg4.sh start dur outlen name barfrac   (Phone.mov -> vert/p_<name>.mp4, 1080x1920)
cd "$HOME/mnt/Recordings"
sp=$(python3 -c "print($2/$3)"); v=$(python3 -c "print(int(943*$5))")
ffmpeg -y -v error -ss $1 -t $2 -i Phone.mov -vf "setpts=PTS/$sp,fps=30,scale=943:1730:flags=lanczos,pad=1080:1920:68:172:color=0x07120f,drawbox=x=68:y=150:w=943:h=5:color=white@0.2:t=fill,drawbox=x=68:y=150:w=$v:h=5:color=0xF6EBDD:t=fill,format=yuv420p" -an -c:v libx264 -preset veryfast -crf 19 Day1-cut/v3/vert/p_$4.mp4
