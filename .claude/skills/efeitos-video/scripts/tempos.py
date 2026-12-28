"""Acha em que segundo cada palavra é dita, para cravar o efeito na fala.

Uso: tempos.py TRANSCRICAO.json palavra [palavra ...] [--depois 3.5]
A transcrição é a de aivacs-estudio/scripts/transcribe.py ({"words": [{"text", "start", "end"}]}).
Compara sem acento e sem pontuação; uma "palavra" com espaço procura a sequência inteira.
--depois S ignora o que vem antes de S segundos (para a 2ª vez que a palavra aparece).
Imprime: palavra, início, fim e as 3 palavras em volta, para conferir.
"""
import argparse
import json
import re
import unicodedata


def norm(t):
    t = unicodedata.normalize('NFD', t.lower())
    return re.sub(r'[^a-z0-9ñ ]', '', ''.join(c for c in t if unicodedata.category(c) != 'Mn'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('transcricao')
    ap.add_argument('palavras', nargs='+')
    ap.add_argument('--depois', type=float, default=0)
    a = ap.parse_args()
    w = json.load(open(a.transcricao))['words']
    ws = [norm(x['text']) for x in w]
    for alvo in a.palavras:
        partes = norm(alvo).split()
        achou = False
        for i in range(len(w) - len(partes) + 1):
            if w[i]['start'] < a.depois:
                continue
            if ws[i:i + len(partes)] == partes:
                ctx = ' '.join(x['text'] for x in w[max(0, i - 3):i + len(partes) + 3])
                print(f'{alvo}\t{w[i]["start"]:.2f}\t{w[i + len(partes) - 1]["end"]:.2f}\t…{ctx}…')
                achou = True
                break
        if not achou:
            print(f'{alvo}\tNÃO ACHEI (confira a grafia na transcrição)')


if __name__ == '__main__':
    main()
