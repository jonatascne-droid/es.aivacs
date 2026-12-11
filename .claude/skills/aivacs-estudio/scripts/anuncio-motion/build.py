# Genera la voz de cada escena, calcula la duración y escribe timing.json para spot.html.
import json, subprocess, sys, os, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
cfg = json.load(open('spots.json')); fine = cfg.pop('_fine'); brand = cfg.pop('_brand', {})
ids = sys.argv[1:] or list(cfg)
MODEL = os.environ.get('TTS_MODEL','gemini-2.5-flash-preview-tts')
PRE = 'Lee en español de España, con voz enérgica, cercana y con ritmo de anuncio de radio: '
def tts(job):
    sid, i, text = job
    out = f'tts/{sid}-{i}.wav'
    if not os.path.exists(out):
        subprocess.run(['python3', 'tts.py', MODEL, 'Puck', PRE + text, out], check=True, capture_output=True)
    return out
jobs = [(sid, i, s['say']) for sid in ids for i, s in enumerate(cfg[sid]['scenes'])]
with cf.ThreadPoolExecutor(2) as ex: list(ex.map(tts, jobs))
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
for sid in ids:
    sp = cfg[sid]; parts = []; t = 0
    for i, s in enumerate(sp['scenes']):
        d = dur(f'tts/{sid}-{i}.wav')
        s['dur'] = round(max(1.9, d + 0.55) + (0.9 if s['type'] in ('cta',) else 0), 2)
        parts.append((t + 0.18, f'tts/{sid}-{i}.wav')); t += s['dur']
    sp['fine'] = fine; sp['brand'] = brand; sp['total'] = round(t, 2); sp['voice'] = parts
    # Pista de voz: cada frase en su escena
    inputs = []; flt = []
    for k, (st, f) in enumerate(parts):
        inputs += ['-i', f]; flt.append(f'[{k}:a]aresample=48000,adelay={int(st*1000)}|{int(st*1000)}[v{k}]')
    flt.append(''.join(f'[v{k}]' for k in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0,apad=whole_dur={t}[a]')
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inputs,'-filter_complex',';'.join(flt),'-map','[a]','-t',str(t),f'tts/{sid}.wav'],check=True)
    print(sid, sp['total'], 's', [s['dur'] for s in sp['scenes']])
json.dump({k: cfg[k] for k in ids} | ({} if len(ids)==len(cfg) else {}), open('timing.json','w'), ensure_ascii=False, indent=1) if len(ids)==len(cfg) else None
if len(ids) != len(cfg):
    old = json.load(open('timing.json')) if os.path.exists('timing.json') else {}
    old.update({k: cfg[k] for k in ids}); json.dump(old, open('timing.json','w'), ensure_ascii=False, indent=1)
