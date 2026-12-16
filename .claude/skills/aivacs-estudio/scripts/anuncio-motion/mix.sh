#!/bin/bash
# Uso: ./mix.sh <spot> [musica.mp3]. Sin música: pista original (music/synth.py). Voz con sidechain, efectos (sfx_track.py) en su bus,
# loudnorm -14 LUFS / -1.5 dBTP, MP4 1080x1920.
set -e; cd "$(dirname "$0")"; r=$1; mus=$2
d=$(python3 -c "import json;print(json.load(open('timing.json'))['$r']['total'])")
if [ -z "$mus" ]; then (cd music && python3 synth.py $d musica-$r.wav >/dev/null); mus=music/musica-$r.wav; pre="volume=0.8"; else pre="loudnorm=I=-22:TP=-2,afade=t=in:d=0.3"; fi
python3 sfx_track.py $r >/dev/null
ffmpeg -y -loglevel error -framerate 30 -i frames/$r/f%05d.jpg -i tts/$r.wav -i "$mus" -i tts/$r-sfx.wav -filter_complex "[1:a]aresample=48000,apad[v];[v]asplit[v1][v2];[2:a]aresample=48000,atrim=0:$d,$pre,afade=t=out:st=$(python3 -c "print($d-1.2)"):d=1.2[m];[m][v1]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[md];[3:a]aresample=48000,volume=0.9[fx];[v2][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart out/$r.mp4
echo "$r $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$r.mp4)s $(( $(stat -c%s out/$r.mp4)/1024 ))KB"
