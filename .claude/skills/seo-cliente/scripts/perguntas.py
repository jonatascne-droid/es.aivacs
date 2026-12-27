"""O que as pessoas digitam no Google sobre um serviço (o papel do Answer the Public, sem limite diário).

Uso: perguntas.py "fontanero" [--cidade Madrid] [--lang es] [--pais es] [--letras] [--out pasta]

Pergunta ao autocompletar do Google o termo combinado com as perguntas e os modificadores mais
comuns em espanhol (cómo, cuánto cuesta, precio, urgente, cerca de mí...) e, com --letras, com cada
letra de a a z. Agrupa as sugestões em perguntas, compra/preço, local e outras.
Sai em <out>/perguntas_<termo>.md e .json. Só biblioteca padrão do Python.
"""
import argparse
import json
import os
import re
import string
import time
import unicodedata
import urllib.parse
import urllib.request

PREFIXOS = ['cómo', 'cuánto cuesta', 'cuánto', 'qué', 'por qué', 'cuál es el mejor', 'dónde', 'cuándo',
            'es necesario', 'se puede', 'mejor']
SUFIXOS = ['precio', 'presupuesto', 'barato', 'urgente', '24 horas', 'cerca de mí', 'opiniones', 'para',
           'o', 'vs', 'sin', 'con', 'que', 'cuanto tarda', 'requisitos', 'subvención', 'ayuda']
PERGUNTA = re.compile(r'^(c[oó]mo|cu[aá]nt[oa]s?|qu[eé]|por ?qu[eé]|cu[aá]l(es)?|d[oó]nde|cu[aá]ndo|qui[eé]n|es |se puede|hay que|vale la pena)|\?', re.I)
COMPRA = re.compile(r'precio|presupuesto|barat|coste|costo|cuesta|tarifa|oferta|financ|subvenc|ayuda|plan renove|comprar|opiniones|mejor|vs\b', re.I)
LOCAL = re.compile(r'cerca|zona|barrio|provincia|madrid|barcelona|valencia|sevilla|málaga|malaga|bilbao|zaragoza|murcia|alicante|24 ?h|urgente|a domicilio', re.I)


def sugestoes(q, lang, pais):
    url = 'https://suggestqueries.google.com/complete/search?' + urllib.parse.urlencode(
        {'client': 'firefox', 'hl': lang, 'gl': pais, 'q': q})
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; AIVACS-SEO-audit/1.0)'})
    with urllib.request.urlopen(req, timeout=15) as r:
        dados = json.loads(r.read().decode('utf-8', 'replace'))
    return dados[1] if len(dados) > 1 else []


def sem_acento(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn').lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('termo')
    ap.add_argument('--cidade', default='')
    ap.add_argument('--lang', default='es')
    ap.add_argument('--pais', default='es')
    ap.add_argument('--letras', action='store_true', help='também termo + a..z (26 pedidos a mais)')
    ap.add_argument('--pausa', type=float, default=0.4)
    ap.add_argument('--out', default='.')
    a = ap.parse_args()

    base = f'{a.termo} {a.cidade}'.strip()
    consultas = [base] + [f'{p} {a.termo}' for p in PREFIXOS] + [f'{base} {s}' for s in SUFIXOS]
    if a.cidade:
        consultas += [f'{p} {a.termo} en {a.cidade}' for p in ('cuánto cuesta', 'mejor')]
    if a.letras:
        consultas += [f'{base} {l}' for l in string.ascii_lowercase]

    vistas, origem = {}, {}
    for q in consultas:
        try:
            for s in sugestoes(q, a.lang, a.pais):
                chave = sem_acento(s)
                if chave not in vistas:
                    vistas[chave] = s
                    origem[s] = q
        except Exception as e:
            print(f'falhou "{q}": {str(e)[:120]}')
        time.sleep(a.pausa)

    grupos = {'Perguntas (viram FAQ, títulos de blog e respostas na página)': [],
              'Compra e preço (página de serviço, tabela de preços, oferta)': [],
              'Local e urgência (páginas por cidade ou bairro, Perfil da Empresa)': [], 'Outras': []}
    nomes = list(grupos)
    for s in vistas.values():
        if PERGUNTA.search(s):
            grupos[nomes[0]].append(s)
        elif COMPRA.search(s):
            grupos[nomes[1]].append(s)
        elif LOCAL.search(s):
            grupos[nomes[2]].append(s)
        else:
            grupos[nomes[3]].append(s)

    os.makedirs(a.out, exist_ok=True)
    nome = re.sub(r'[^a-z0-9]+', '-', sem_acento(base)).strip('-')
    json.dump({'termo': base, 'consultas': len(consultas), 'grupos': grupos, 'origem': origem},
              open(os.path.join(a.out, f'perguntas_{nome}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    linhas = [f'# O que buscam sobre "{base}" (autocompletar do Google, {a.pais.upper()})', '',
              f'{len(vistas)} buscas diferentes em {len(consultas)} consultas. O autocompletar mostra o que é muito '
              'buscado, mas não dá volume: confira o volume das principais no Planejador de Palavras-chave.', '']
    for g, itens in grupos.items():
        if itens:
            linhas += [f'## {g} ({len(itens)})', ''] + [f'- {s}' for s in sorted(itens)] + ['']
    caminho = os.path.join(a.out, f'perguntas_{nome}.md')
    open(caminho, 'w', encoding='utf-8').write('\n'.join(linhas))
    print(f'{len(vistas)} buscas -> {caminho}')


if __name__ == '__main__':
    main()
