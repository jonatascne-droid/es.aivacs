# Pista de efectos (SFX Kit, CC0) sincronizada con los golpes de spot.html.
# Solo los 3-5 momentos clave de cada anuncio (motion-library: "sync the key actions, not every cut").
# Uso: python3 sfx_track.py <spot>  ->  tts/<spot>-sfx.wav
import json, subprocess, sys, os, random
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sid = sys.argv[1]
sp = json.load(open('timing.json'))[sid]
random.seed(sid)
ev = []  # (segundo del golpe, archivo, dB)
t = 0
for s in sp['scenes']:
    ty = s['type']
    if ty == 'hook':
        kit = ['impact-heavy-hard', 'impact-heavy-firm', 'impact-medium-firm']
        for i, _ in enumerate(s['lines']):
            if i == 0:
                ev.append((t + 0.02, 'whoosh-fast-medium', -10))
            ev.append((t + i * 0.34 + 0.15, kit[min(i, 2)], -4 - 2 * i))
    elif ty == 'badge':
        ev.append((t + 0.26, 'impact-heavy-firm', -5))
    elif ty == 'versus':
        ev.append((t + 0.82, 'pop-large-in', -6))
    elif ty == 'price':
        ev.append((t + 1.35, 'money-coin-drop', -7))
    elif ty == 'list':
        for i in range(len(s['items'])):
            ev.append((t + 0.08 + (i + 1) * 0.16 + 0.1, 'pop-small-in', -14 + random.uniform(-1.5, 1.5)))
    elif ty == 'cta':
        ev.append((t + 0.64, 'notification-message-in-soft', -6))
    t += s['dur']

# Punto de sincronía de cada sonido (el golpe no está al principio del archivo)
SYNC = {'whoosh-fast-medium': 0.096, 'impact-heavy-hard': 0.010, 'impact-heavy-firm': 0.011, 'impact-medium-firm': 0.012,
        'pop-large-in': 0.011, 'pop-small-in': 0.010, 'money-coin-drop': 0.010, 'notification-message-in-soft': 0.046}
inputs, flt = [], []
for k, (at, name, db) in enumerate(ev):
    start = max(0, at - SYNC[name])
    rate = 1 + random.uniform(-0.05, 0.05)  # variación de tono (round robin)
    inputs += ['-i', f'sfx/{name}.wav']
    flt.append(f'[{k}:a]aresample=48000,asetrate={int(48000*rate)},aresample=48000,volume={db:.1f}dB,adelay={int(start*1000)}|{int(start*1000)}[s{k}]')
flt.append(''.join(f'[s{k}]' for k in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,'
           # sala común ligera para todo el bus de efectos
           f'aecho=0.8:0.5:40|70:0.18|0.10,apad=whole_dur={sp["total"]}[a]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(flt), '-map', '[a]',
                '-ac', '2', '-t', str(sp['total']), f'tts/{sid}-sfx.wav'], check=True)
print(sid, len(ev), 'efectos')
