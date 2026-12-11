#!/bin/bash
# Uso: ./mix.sh <spot>. Música original + voz con sidechain, loudnorm -14 LUFS, MP4 1080x1920.
set -e; cd "$(dirname "$0")"; r=$1
d=$(python3 -c "import json;print(json.load(open('timing.json'))['$r']['total'])")
(cd music && python3 synth.py $d musica-$r.wav >/dev/null)
ffmpeg -y -loglevel error -framerate 30 -i frames/$r/f%05d.jpg -i tts/$r.wav -i music/musica-$r.wav -filter_complex "[1:a]aresample=48000,apad[v];[v]asplit[v1][v2];[2:a]aresample=48000,volume=0.8,afade=t=out:st=$(python3 -c "print($d-1.2)"):d=1.2[m];[m][v1]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[md];[v2][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart out/$r.mp4
echo "$r $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$r.mp4)s $(( $(stat -c%s out/$r.mp4)/1024 ))KB"
