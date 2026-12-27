"""Varredura de SEO técnico de um site (o papel do Screaming Frog, sem instalar nada).

Uso: varrer.py https://site.es [--max 150] [--out pasta] [--pausa 0.5]

Segue os links internos a partir da home (e do sitemap.xml, se houver), respeita o robots.txt
e anota por página: status, redirecionamentos, título, descrição, H1, canonical, noindex, idioma,
imagens sem alt ou sem tamanho, schema (JSON-LD), palavras e peso do HTML. Também confere robots.txt,
sitemap e links internos quebrados.

Sai em <out>/varredura.json (tudo) e <out>/varredura.md (problemas por prioridade).
Só biblioteca padrão do Python.
"""
import argparse
import collections
import gzip
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

UA = 'Mozilla/5.0 (compatible; AIVACS-SEO-audit/1.0)'
PAGINA = ('', '.html', '.htm', '.php', '.asp', '.aspx')


def baixar(url, metodo='GET', limite=3_000_000):
    """Uma requisição sem seguir redirecionamento: (status, headers, corpo, erro)."""
    class SemRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    abrir = urllib.request.build_opener(SemRedirect)
    req = urllib.request.Request(url, method=metodo, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    try:
        with abrir.open(req, timeout=25) as r:
            corpo = r.read(limite)
            hd = {k.lower(): v for k, v in r.headers.items()}
            if hd.get('content-encoding') == 'gzip':
                corpo = gzip.decompress(corpo)
            return r.status, hd, corpo, None
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in (e.headers or {}).items()}, b'', None
    except Exception as e:  # rede, TLS, tempo esgotado
        return None, {}, b'', str(e)[:200]


def seguir(url, max_saltos=6):
    """Segue redirecionamentos: (cadeia de (url, status), status final, headers, corpo, erro)."""
    cadeia = []
    for _ in range(max_saltos):
        st, hd, corpo, erro = baixar(url)
        cadeia.append((url, st))
        if st in (301, 302, 303, 307, 308) and hd.get('location'):
            url = urllib.parse.urljoin(url, hd['location'])
            continue
        return cadeia, st, hd, corpo, erro
    return cadeia, 'loop', {}, b'', 'redirecionamentos demais'


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.links, self.h1, self.h2 = '', {}, [], [], []
        self.canonical, self.lang, self.hreflang, self.imgs, self.jsonld = None, None, [], [], []
        self._em, self._buf, self._texto, self._pular = None, [], [], 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'html':
            self.lang = a.get('lang')
        elif tag == 'title':
            self._em, self._buf = 'title', []
        elif tag in ('h1', 'h2'):
            self._em, self._buf = tag, []
        elif tag == 'meta':
            chave = (a.get('name') or a.get('property') or '').lower()
            if chave:
                self.meta[chave] = a.get('content', '')
        elif tag == 'link':
            rel = a.get('rel', '').lower()
            if 'canonical' in rel:
                self.canonical = a.get('href')
            if 'alternate' in rel and a.get('hreflang'):
                self.hreflang.append((a['hreflang'], a.get('href')))
        elif tag == 'a' and a.get('href'):
            self.links.append((a['href'], a.get('rel', '')))
        elif tag == 'img':
            self.imgs.append(a)
        elif tag == 'script':
            self._pular += 1
            if 'ld+json' in a.get('type', ''):
                self._em, self._buf = 'jsonld', []
        elif tag in ('style', 'noscript', 'svg'):
            self._pular += 1

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg'):
            self._pular = max(0, self._pular - 1)
        if self._em and tag == ('script' if self._em == 'jsonld' else self._em):
            texto = ''.join(self._buf).strip()
            if self._em == 'title':
                self.title = ' '.join(texto.split())
            elif self._em in ('h1', 'h2'):
                getattr(self, self._em).append(' '.join(texto.split()))
            else:
                self.jsonld.append(texto)
            self._em = None

    def handle_data(self, data):
        if self._em:
            self._buf.append(data)
        if not self._pular:
            self._texto.append(data)

    def palavras(self):
        return len(re.findall(r'\w+', ' '.join(self._texto)))


def tipos_jsonld(blocos):
    tipos, erros = [], 0
    def coletar(o):
        if isinstance(o, dict):
            t = o.get('@type')
            if t:
                tipos.extend(t if isinstance(t, list) else [t])
            for v in o.values():
                coletar(v)
        elif isinstance(o, list):
            for v in o:
                coletar(v)
    for b in blocos:
        try:
            coletar(json.loads(b))
        except ValueError:
            erros += 1
    return sorted(set(map(str, tipos))), erros


def normal(url):
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme, p.netloc.lower(), p.path or '/', p.query, ''))


def eh_pagina(url):
    caminho = urllib.parse.urlsplit(url).path.lower()
    ext = os.path.splitext(caminho)[1]
    return ext in PAGINA


def urls_do_sitemap(url, vistos=None, limite=2000):
    vistos = vistos or set()
    if url in vistos or len(vistos) > 20:
        return []
    vistos.add(url)
    _, st, _, corpo, _ = seguir(url)
    if st != 200 or not corpo:
        return []
    if url.endswith('.gz'):
        try:
            corpo = gzip.decompress(corpo)
        except OSError:
            pass
    texto = corpo.decode('utf-8', 'replace')
    locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', texto)
    if '<sitemapindex' in texto:
        saida = []
        for loc in locs:
            saida += urls_do_sitemap(loc, vistos, limite)
        return saida[:limite]
    return locs[:limite]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('site')
    ap.add_argument('--max', type=int, default=150, help='máximo de páginas (padrão 150)')
    ap.add_argument('--out', default='.')
    ap.add_argument('--pausa', type=float, default=0.5, help='segundos entre pedidos')
    args = ap.parse_args()

    inicio = args.site if '://' in args.site else 'https://' + args.site
    cadeia, st, _, _, erro = seguir(inicio)
    if st != 200:
        sys.exit(f'A home não abriu (status {st}, {erro}). Cadeia: {cadeia}')
    home = normal(cadeia[-1][0])
    base = urllib.parse.urlsplit(home)
    raiz = f'{base.scheme}://{base.netloc}'
    os.makedirs(args.out, exist_ok=True)

    site = {'home': home, 'cadeia_home': cadeia}
    # versões do domínio (http/https e, num domínio principal, com e sem www) devem cair na mesma home
    host = base.netloc.removeprefix('www.')
    rotulos = host.split('.')
    principal = base.netloc.startswith('www.') or len(rotulos) == 2 or (len(rotulos) == 3 and rotulos[-2] in ('com', 'co', 'org', 'net', 'gob', 'edu'))
    nomes = [host] + ([f'www.{host}'] if principal else [])
    variantes = {}
    for nome in nomes:
        for esquema in ('http', 'https'):
            v = f'{esquema}://{nome}/'
            c, s, _, _, e = seguir(v)
            variantes[v] = {'final': normal(c[-1][0]) if s == 200 else None, 'status': s, 'saltos': len(c) - 1, 'erro': e}
    site['variantes'] = variantes

    st_r, _, corpo_r, _ = baixar(raiz + '/robots.txt')
    robots = urllib.robotparser.RobotFileParser()
    robots.parse(corpo_r.decode('utf-8', 'replace').splitlines() if st_r == 200 else [])
    sitemaps_robots = re.findall(r'(?im)^\s*sitemap:\s*(\S+)', corpo_r.decode('utf-8', 'replace')) if st_r == 200 else []
    site['robots'] = {'status': st_r, 'sitemaps': sitemaps_robots,
                      'bloqueia_tudo': st_r == 200 and not robots.can_fetch('*', home)}
    sm_urls = []
    for sm in (sitemaps_robots or [raiz + '/sitemap.xml', raiz + '/sitemap_index.xml']):
        sm_urls += urls_do_sitemap(sm)
    sm_urls = [normal(u) for u in sm_urls if urllib.parse.urlsplit(u).netloc.removeprefix('www.') == host]
    site['sitemap'] = {'urls': len(set(sm_urls))}

    fila = collections.deque([home] + sorted(set(sm_urls)))
    vistos, paginas, destinos = set(), {}, collections.defaultdict(set)
    while fila and len(paginas) < args.max:
        url = fila.popleft()
        if url in vistos:
            continue
        vistos.add(url)
        if not robots.can_fetch('*', url):
            paginas[url] = {'status': 'bloqueada no robots.txt'}
            continue
        cad, st, hd, corpo, erro = seguir(url)
        time.sleep(args.pausa)
        info = {'status': st, 'saltos': len(cad) - 1, 'final': cad[-1][0], 'erro': erro,
                'no_sitemap': url in sm_urls}
        tipo = hd.get('content-type', '')
        if st == 200 and 'html' in tipo:
            L = Leitor()
            texto = corpo.decode('utf-8', 'replace')
            L.feed(texto)
            robots_meta = (L.meta.get('robots', '') + ' ' + hd.get('x-robots-tag', '')).lower()
            tipos, erros_ld = tipos_jsonld(L.jsonld)
            info.update({
                'title': L.title, 'description': L.meta.get('description', ''), 'h1': L.h1, 'h2': len(L.h2),
                'canonical': L.canonical, 'noindex': 'noindex' in robots_meta, 'lang': L.lang,
                'viewport': 'viewport' in L.meta, 'og_image': bool(L.meta.get('og:image')),
                'hreflang': L.hreflang, 'schema': tipos, 'schema_erros': erros_ld,
                'imgs': len(L.imgs), 'imgs_sem_alt': sum(1 for i in L.imgs if 'alt' not in i),
                'imgs_sem_tamanho': sum(1 for i in L.imgs if not (i.get('width') and i.get('height'))),
                'palavras': L.palavras(), 'kb_html': round(len(corpo) / 1024),
            })
            for href, rel in L.links:
                alvo = urllib.parse.urljoin(cad[-1][0], href.strip())
                if not alvo.startswith(('http://', 'https://')):
                    continue
                n = normal(alvo)
                if urllib.parse.urlsplit(n).netloc.removeprefix('www.') != host:
                    continue
                destinos[n].add(url)
                if n not in vistos and eh_pagina(n):
                    fila.append(n)
        paginas[url] = info

    # links internos para recursos que não são página (pdf, imagens): só confere o status
    for alvo in list(destinos):
        if alvo not in paginas and len(paginas) < args.max * 2:
            st, _, _, erro = baixar(alvo, 'HEAD')
            if st in (405, 403, 501):
                st, _, _, erro = baixar(alvo)
            paginas[alvo] = {'status': st, 'erro': erro, 'recurso': True}
            time.sleep(args.pausa / 2)

    problemas = analisar(site, paginas, destinos, args.max)
    json.dump({'site': site, 'paginas': paginas, 'problemas': problemas,
               'links_para': {k: sorted(v) for k, v in destinos.items()}},
              open(os.path.join(args.out, 'varredura.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(args.out, 'varredura.md'), 'w', encoding='utf-8') as f:
        f.write(relatorio(site, paginas, problemas))
    html = [p for p in paginas.values() if 'title' in p]
    print(f'{len(html)} páginas HTML lidas, {len(paginas)} URLs no total, {len(problemas)} tipos de problema.')
    print(f'-> {os.path.join(args.out, "varredura.md")}')


def analisar(site, paginas, destinos, maximo):
    P = []
    def add(prio, oque, urls, como):
        if urls:
            P.append({'prioridade': prio, 'problema': oque, 'quantas': len(urls), 'exemplos': sorted(urls)[:8], 'como_corrigir': como})

    html = {u: p for u, p in paginas.items() if 'title' in p}
    if site['robots']['bloqueia_tudo']:
        add(1, 'robots.txt bloqueia o site inteiro', [site['home']], 'Tirar o "Disallow: /" do robots.txt.')
    quebradas = [u for u, p in paginas.items() if isinstance(p.get('status'), int) and p['status'] >= 400 or p.get('erro')]
    add(1, 'Links internos quebrados (4xx/5xx ou sem resposta)',
        [f'{u} (status {paginas[u].get("status")}, linkada em {len(destinos.get(u, []))} página(s))' for u in quebradas],
        'Corrigir o link ou redirecionar (301) para a página certa. Veja "links_para" no JSON.')
    add(1, 'Páginas com noindex', [u for u, p in html.items() if p['noindex']],
        'Se a página deve aparecer no Google, tirar o noindex.')
    var = site['variantes']
    finais = {v['final'] for v in var.values() if v['final']}
    if len(finais) > 1 or any(v['status'] is not None and v['status'] != 200 for v in var.values()):
        add(1, 'Versões do domínio (http/https, com/sem www) não caem todas na mesma home',
            [f'{k} -> {v["final"] or v["status"]}' for k, v in var.items()],
            'Redirecionar (301) todas as versões para uma só, em https.')
    add(3, 'Versão do domínio que não abre (quem digitar assim não chega ao site)',
        [f'{k} ({v["erro"]})' for k, v in var.items() if v['status'] is None],
        'Criar o registro de DNS e redirecionar (301) para a versão principal.')
    add(2, 'Versão http não redireciona para https', [k for k, v in var.items() if k.startswith('http:') and v['saltos'] == 0 and v['status'] == 200],
        'Forçar https com redirecionamento 301.')
    add(2, 'Sem título', [u for u, p in html.items() if not p['title']], 'Escrever um <title> único por página.')
    titulos = collections.defaultdict(list)
    for u, p in html.items():
        if p['title']:
            titulos[p['title']].append(u)
    add(2, 'Títulos repetidos', [f'"{t}": {len(us)} páginas' for t, us in titulos.items() if len(us) > 1],
        'Cada página com título próprio: serviço + cidade + marca.')
    add(3, 'Título longo (mais de 60 caracteres, o Google corta)', [f'{u} ({len(p["title"])})' for u, p in html.items() if len(p['title']) > 60],
        'Encurtar para 50-60 caracteres, com a palavra principal no começo.')
    add(3, 'Título curto (menos de 25 caracteres)', [f'{u}: "{p["title"]}"' for u, p in html.items() if 0 < len(p['title']) < 25],
        'Incluir o serviço e a cidade.')
    add(2, 'Sem meta description', [u for u, p in html.items() if not p['description']],
        'Escrever 140-160 caracteres que façam clicar (benefício + chamada).')
    descs = collections.defaultdict(list)
    for u, p in html.items():
        if p['description']:
            descs[p['description']].append(u)
    add(3, 'Meta descriptions repetidas', [f'{len(us)} páginas com a mesma' for d, us in descs.items() if len(us) > 1],
        'Uma descrição própria por página.')
    add(2, 'Sem H1', [u for u, p in html.items() if not p['h1']], 'Um H1 por página com o assunto principal.')
    add(3, 'Mais de um H1', [f'{u} ({len(p["h1"])})' for u, p in html.items() if len(p['h1']) > 1], 'Deixar um H1; os outros viram H2.')
    add(2, 'Sem canonical', [u for u, p in html.items() if not p['canonical']], 'Adicionar <link rel="canonical"> apontando para a própria URL.')
    add(2, 'Canonical aponta para outra página', [f'{u} -> {p["canonical"]}' for u, p in html.items()
                                                   if p['canonical'] and normal(urllib.parse.urljoin(u, p['canonical'])) != normal(p['final'])],
        'Conferir se é de propósito (página duplicada) ou erro de modelo.')
    add(2, 'Sem lang no <html>', [u for u, p in html.items() if not p['lang']], 'Usar <html lang="es">.')
    add(2, 'Sem meta viewport (não se adapta ao celular)', [u for u, p in html.items() if not p['viewport']], 'Adicionar <meta name="viewport" content="width=device-width, initial-scale=1">.')
    add(3, 'Pouco texto (menos de 300 palavras)', [f'{u} ({p["palavras"]})' for u, p in html.items() if p['palavras'] < 300],
        'Páginas de serviço precisam explicar o serviço, a área, preços ou faixas, dúvidas frequentes e provas.')
    add(3, 'Imagens sem alt', [f'{u} ({p["imgs_sem_alt"]}/{p["imgs"]})' for u, p in html.items() if p['imgs_sem_alt']],
        'Descrever cada imagem no alt (vazio só para decorativas).')
    add(3, 'Imagens sem width/height (a página pula ao carregar)', [f'{u} ({p["imgs_sem_tamanho"]}/{p["imgs"]})' for u, p in html.items() if p['imgs_sem_tamanho']],
        'Declarar width e height (ou aspect-ratio) em cada imagem.')
    add(2, 'JSON-LD com erro de sintaxe', [u for u, p in html.items() if p['schema_erros']], 'Corrigir o JSON (vírgulas, aspas); validar no Teste de pesquisa aprimorada.')
    add(3, 'Sem schema (JSON-LD)', [u for u, p in html.items() if not p['schema']],
        'Pelo menos LocalBusiness (ou o tipo do negócio) na home e Service nas páginas de serviço. Skill `schema`.')
    add(3, 'Sem og:image (link compartilhado sai sem imagem)', [u for u, p in html.items() if not p['og_image']], 'Adicionar og:title, og:description e og:image.')
    add(3, 'Redirecionamento em cadeia (mais de 1 salto)', [f'{u} ({p["saltos"]} saltos)' for u, p in paginas.items() if p.get('saltos', 0) > 1],
        'Apontar o link direto para o destino final.')
    if not site['sitemap']['urls']:
        add(2, 'Sem sitemap.xml', [site['home']], 'Gerar sitemap.xml e citá-lo no robots.txt e no Search Console.')
    else:
        fora = [u for u, p in html.items() if not p.get('no_sitemap') and not p['noindex']]
        add(3, 'Páginas indexáveis fora do sitemap', fora, 'Incluir no sitemap.xml.')
    if site['robots']['status'] != 200:
        add(3, 'Sem robots.txt', [site['home']], 'Criar robots.txt com a linha Sitemap:.')
    if len(html) >= maximo:
        add(3, f'Varredura parou no limite de {maximo} páginas', [site['home']], 'Rodar de novo com --max maior.')
    return sorted(P, key=lambda x: (x['prioridade'], -x['quantas']))


def relatorio(site, paginas, problemas):
    html = [p for p in paginas.values() if 'title' in p]
    linhas = [f'# Varredura de {site["home"]}', '',
              f'- Páginas HTML lidas: {len(html)} · URLs no sitemap: {site["sitemap"]["urls"]} · robots.txt: {site["robots"]["status"]}',
              f'- Schema encontrado: {", ".join(sorted({t for p in html for t in p["schema"]})) or "nenhum"}', '']
    nomes = {1: 'Urgente', 2: 'Importante', 3: 'Melhoria'}
    for prio in (1, 2, 3):
        grupo = [p for p in problemas if p['prioridade'] == prio]
        if not grupo:
            continue
        linhas += [f'## {nomes[prio]}', '']
        for p in grupo:
            linhas.append(f'- **{p["problema"]}** ({p["quantas"]}). {p["como_corrigir"]}')
            linhas += [f'  - {e}' for e in p['exemplos'][:5]]
        linhas.append('')
    if not problemas:
        linhas.append('Nenhum problema técnico encontrado nas páginas lidas.')
    return '\n'.join(linhas) + '\n'


if __name__ == '__main__':
    main()
