#!/bin/bash
# Render one video with its version-3 voiceover (runs on GitHub). Usage: tools/render_one.sh NAME OUTDIR
set -e
N=$1; OUT=$2; W=$(pwd); B=/tmp/b/$N
rm -rf $B; mkdir -p /tmp/b $OUT; cp -r render-src/$N $B
cp voiceovers-v3/$N.mp3 voiceovers-v3/$N.words.json $B/
cd $B
sed -i 's#^ROOT = "/home/user/v[0-9]*/"#ROOT = os.path.dirname(os.path.abspath(__file__)) + "/"#' timeline.py
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $N.mp3)
python3 -c "import json,timeline; t=timeline.aligned('$N.words.json', $D); json.dump(t, open('timeline.json','w')); print('matched', t['matched'], 'of', t['total'])"
sed -i "s#/tmp/voice48.wav#/tmp/voice_$N.wav#g" audio.py
python3 audio.py $N.mp3 mix.wav | tee audio.log
python3 render.py full raw.mp4 > render.log 2>&1 || { tail -30 render.log; exit 1; }
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 raw.mp4)
VB=$(python3 -c "print(int((94*8*1024*1024/$DUR - 192000)/1000))")
ffmpeg -y -loglevel error -i raw.mp4 -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -passlogfile /tmp/p_$N -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i raw.mp4 -i mix.wav -c:v libx264 -preset slow -b:v ${VB}k -pass 2 -passlogfile /tmp/p_$N -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest "$OUT/$N.mp4"
cp timeline.json $OUT/$N.timeline.json; cp audio.log $OUT/$N.audio.log
ls -la $OUT
