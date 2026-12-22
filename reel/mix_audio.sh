#!/bin/bash
# Final audio: cleaned voiceover + music (ducked under the voice) onto the picture file.
# usage: mix_audio.sh picture.mp4 voice_raw.wav music.wav out.mp4 duration_seconds
set -e
PIC=$1; VRAW=$2; MUS=$3; OUT=$4; DUR=$5
CLEAN="highpass=f=85,afftdn=nr=14:nf=-42:tn=1,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1:g=2,equalizer=f=8000:t=h:w=0.7:g=1,acompressor=threshold=-22dB:ratio=3:makeup=4,alimiter=limit=0.9"
ffmpeg -y -v error -i "$VRAW" -af "$CLEAN" -ar 48000 -ac 1 voice_clean.wav
ffmpeg -y -v error -i "$PIC" -i voice_clean.wav -i "$MUS" -filter_complex \
"[0:a]aformat=channel_layouts=stereo,volume=0.9,apad=whole_dur=$DUR[pa];\
[1:a]aformat=sample_rates=48000:channel_layouts=mono,pan=stereo|c0=c0|c1=c0,apad=whole_dur=$DUR[vo];\
[pa][vo]amix=inputs=2:normalize=0,atrim=0:$DUR[vm];[vm]asplit=2[vm1][vm2];\
[2:a]aformat=sample_rates=48000:channel_layouts=mono,pan=stereo|c0=c0|c1=c0,volume=0.75,apad=whole_dur=$DUR,atrim=0:$DUR[mu];\
[mu][vm1]sidechaincompress=threshold=0.03:ratio=3.5:attack=30:release=400[md];\
[vm2][md]amix=inputs=2:normalize=0,loudnorm=I=-14.5:TP=-2:LRA=9,alimiter=limit=0.8:level=0,atrim=0:$DUR[aout]" \
-map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k "$OUT"
