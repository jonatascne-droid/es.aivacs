#!/usr/bin/env python3
"""Narração com voz clonada (Chatterbox Multilingual, MIT), rodando na própria sessão, sem placa de vídeo.

Sem --amostra, usa a voz padrão do modelo (serve para teste, não é voz espanhola nativa).

Uso (com o Python do ambiente da skill, ~/.cache/voz-clonada/venv/bin/python; veja instalar.sh):
  narrar.py --amostra voz.wav --texto "Frase uno. Frase dos." --saida narracion.wav
  narrar.py --amostra voz.wav --arquivo roteiro.txt --saida narracion.wav      # uma fala por linha
  narrar.py --amostra voz.wav --projeto <projeto do aivacs-estudio>             # lê audio_request.json

--projeto: gera assets/voice/full.wav (48 kHz, mono, 16 bits) com as falas de audio_request.json em ordem e
uma pausa entre elas. Depois rode `aivacs-estudio/scripts/tts_align.py <projeto> --reuse` para cortar por fala
e marcar o tempo de cada palavra, exatamente como com a voz do Gemini.

Opções de voz: --idioma es (padrão), --expressao 0.5 (0.3 calmo … 0.8 animado), --cfg 0.5 (mais baixo = fala mais
pausada e menos sotaque da amostra; 0 quando a amostra é de outro idioma), --pausa 0.45 (segundos entre falas).
A saída leva a marca d'água inaudível do Chatterbox (Perth), que identifica o áudio como gerado por IA.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time

os.environ.setdefault('TQDM_DISABLE', '1')  # sem barra de progresso no log

a = argparse.ArgumentParser()
a.add_argument('--amostra', help='WAV/MP3/M4A/OGG de 10 a 20 s da voz a clonar (sem ela, usa a voz padrão do modelo)')
g = a.add_mutually_exclusive_group(required=True)
g.add_argument('--texto')
g.add_argument('--arquivo')
g.add_argument('--projeto')
a.add_argument('--saida')
a.add_argument('--idioma', default='es')
a.add_argument('--expressao', type=float, default=0.5)
a.add_argument('--cfg', type=float, default=0.5)
a.add_argument('--pausa', type=float, default=0.45)
a.add_argument('--modelo', default='v3', help='versão do modelo multilíngue (t3_model)')
args = a.parse_args()

if args.projeto:
    req = json.load(open(os.path.join(args.projeto, 'audio_request.json'), encoding='utf-8'))
    falas = [l.get('say', l['text']) for l in req['lines']]
    saida = os.path.join(args.projeto, 'assets', 'voice', 'full.wav')
else:
    texto = args.texto if args.texto else open(args.arquivo, encoding='utf-8').read()
    falas = [l.strip() for l in (texto.splitlines() if args.arquivo else re.split(r'(?<=[.!?…])\s+', texto)) if l.strip()]
    # Frase de 1 a 3 palavras sozinha sai instável (testado: "Todo." virou ruído); junta com a anterior.
    juntas = []
    for f in falas:
        if juntas and len(f.split()) <= 3 and not args.arquivo:
            juntas[-1] = juntas[-1].rstrip('.') + ', ' + f[0].lower() + f[1:]
        else:
            juntas.append(f)
    falas = juntas
    saida = args.saida or 'narracion.wav'
if not falas:
    sys.exit('nenhuma fala para narrar')
os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)

import torch  # noqa: E402  (carrega depois de validar os argumentos)
import torchaudio as ta  # noqa: E402
from chatterbox.mtl_tts import ChatterboxMultilingualTTS  # noqa: E402

torch.set_num_threads(max(1, os.cpu_count() or 1))
device = 'cuda' if torch.cuda.is_available() else 'cpu'
with tempfile.TemporaryDirectory() as tmp:
    amostra = None
    if args.amostra:  # qualquer formato -> WAV mono 24 kHz, cortado em 20 s
        amostra = os.path.join(tmp, 'amostra.wav')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', args.amostra, '-t', '20', '-ac', '1', '-ar', '24000', amostra], check=True)
    t0 = time.time()
    model = ChatterboxMultilingualTTS.from_pretrained(device=device, t3_model=args.modelo)
    print(f'modelo carregado em {time.time() - t0:.0f} s ({device})', flush=True)
    partes = []
    silencio = torch.zeros(1, int(model.sr * args.pausa))
    for i, fala in enumerate(falas, 1):
        t1 = time.time()
        wav = model.generate(fala, language_id=args.idioma, audio_prompt_path=amostra,
                             exaggeration=args.expressao, cfg_weight=args.cfg)
        dur = wav.shape[-1] / model.sr
        print(f'{i}/{len(falas)} {dur:.1f} s de áudio em {time.time() - t1:.0f} s · {fala[:60]}', flush=True)
        partes += [wav.cpu(), silencio]
    bruto = os.path.join(tmp, 'bruto.wav')
    ta.save(bruto, torch.cat(partes[:-1], dim=-1), model.sr)
    # 48 kHz mono 16 bits, o formato que o tts_align.py e o resto do kit esperam
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', bruto, '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', saida], check=True)
print('salvo:', saida)
if args.projeto:
    print(f'próximo passo: python3 .claude/skills/aivacs-estudio/scripts/tts_align.py {args.projeto} --reuse')
