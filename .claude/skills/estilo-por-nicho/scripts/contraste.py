"""Confere uma paleta: contraste entre as cores (WCAG) e qual texto usar em cima de cada uma.

Uso: contraste.py "#EFE8DC" "#1B2A4A" "#F5A623" [--nomes base apoio acento]

Para cada par mostra a razão de contraste e se passa em texto normal (4,5:1), texto grande ou
ícone/botão (3:1). Para cada cor diz se o texto em cima deve ser preto ou branco.
"""
import argparse
import itertools


def lum(hexa):
    h = hexa.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    canais = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def razao(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cores', nargs='+')
    ap.add_argument('--nomes', nargs='*')
    a = ap.parse_args()
    nomes = a.nomes if a.nomes and len(a.nomes) == len(a.cores) else a.cores
    rotulo = dict(zip(a.cores, nomes))
    print('Pares:')
    for x, y in itertools.combinations(a.cores, 2):
        r = razao(x, y)
        nivel = 'texto normal OK' if r >= 4.5 else 'só texto grande ou botão/ícone' if r >= 3 else 'NÃO serve para texto'
        print(f'  {rotulo[x]} x {rotulo[y]}: {r:.2f}:1 — {nivel}')
    print('Texto em cima de cada cor:')
    for c in a.cores:
        preto, branco = razao(c, '#000000'), razao(c, '#FFFFFF')
        melhor = 'preto' if preto >= branco else 'branco'
        print(f'  {rotulo[c]} {c}: texto {melhor} ({max(preto, branco):.2f}:1)')


if __name__ == '__main__':
    main()
