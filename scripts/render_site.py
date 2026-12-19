#!/usr/bin/env python3
"""Build the static GitHub Pages site from the same data as the SVG maps."""
import argparse
from collections import Counter
import csv
from html import escape as h
from pathlib import Path
import re
import shutil
import unicodedata

from render_landscape import AS_OF, ROOT, TRACKS, SHORT, load_organizations, load_rows

DOMAIN = 'https://awesome-kagent.coolgpu.cn'
REPO = 'https://github.com/GonChen/awesome-LLM-driven-kernel-generation'
LABELS = ('LLMs for kernels', 'Kernel agents', 'Datasets & libraries', 'Kernel evaluation',
          'Model optimization', 'End-to-end AI infra')
CODES = ('llm', 'agent', 'data', 'bench', 'model', 'infra')
META = dict(zip(TRACKS, zip(CODES, LABELS)))
READ = dict(zip(TRACKS, (
    'Compare the execution reward, data provenance and correctness rate before comparing latency. Check whether held-out tasks and devices differ from training.',
    'Look for the actual search loop: proposal, correctness checks, timing/profiling and acceptance. Compare wall time and candidate budget as well as the winning kernel.',
    'Check what the artifact actually offers: task definitions, reference implementations, traces or an implementation library. Availability does not imply training-set use.',
    'Check the strongest comparison baseline, test distributions, tolerance, timing protocol and robustness beyond the published test inputs.',
    'Compare the entire measured model region or step at the same precision, batch, context and quality. An individual operator gain does not establish end-to-end benefit.',
    'Check the optimized system and workload, and look for matched service latency and throughput or time to the same training quality. Distinguish diagnostics and benchmarks from deployed optimizations.',
)))

# EvoInf is an umbrella community, not an indexed optimization project.
EVOINF_PROJECTS = ('EvoKernel', 'EvoInfer', 'EvoEngine', 'ApxInf')


def slug(name):
    name = unicodedata.normalize('NFKD', name.replace('μ', 'mu').replace('µ', 'mu'))
    return re.sub(r'[^a-z0-9]+', '-', name.encode('ascii', 'ignore').decode().lower()).strip('-')


def item_details():
    with (ROOT / 'data/site-details.tsv').open(encoding='utf-8', newline='') as f:
        items = list(csv.DictReader(f, delimiter='\t'))
    details = {item['name']: item for item in items}
    if len(details) != len(items):
        raise ValueError('Duplicate site detail')
    return details


def link(url, label, cls=''):
    assert url.startswith('https://') or not re.match(r'[^/]+:', url)
    return f'<a class="{h(cls)}" href="{h(url)}">{h(label)}</a>'


def references(row, extra, readme):
    urls = {}
    def add(url, label):
        key = re.sub(r'^https://arxiv.org/(abs|pdf|html)/', 'arxiv:', url).removesuffix('.pdf')
        if url:
            urls.setdefault(key, (url, label))
    add(row['url'], 'Primary reference')
    if extra.get('reference'):
        add(extra['reference'], extra['reference_label'])
    # Preserve upstream paper/code pairs only from lines with the same canonical URL.
    arxiv_id = re.search(r'arxiv\.org/(?:abs|pdf|html)/([0-9.]+)', row['url'])
    for line in readme.splitlines():
        if not line.startswith(r'\['):
            continue
        links = re.findall(r'\[\\\[([^\]]+)\\\]\]\((https://[^)\s]+)\)', line)
        if not any(url.rstrip('/') == row['url'].rstrip('/') or (
            arxiv_id and re.search(r'arxiv\.org/(?:abs|pdf|html)/' + re.escape(arxiv_id[1]) + r'(?:v\d+)?(?:\.pdf)?$', url)
        ) for _, url in links):
            continue
        for label, url in links:
            add(url, {'code': 'Source code', 'paper': 'Paper', 'blog': 'Engineering article'}.get(label, 'Project resource'))
    add(row['attribution_source'], 'Organization attribution')
    return urls.values()


def marks(row, orgs, prefix, full=False):
    parts = []
    for key in row['org_ids']:
        org = orgs[key]
        label = org['name'] if full else org['label']
        image = (f'<img src="{prefix}marks/{key}.png" width="22" height="22" alt="" loading="lazy">'
                 if org['mark'] else '')
        parts.append(f'<span class="org">{image}{h(label)}</span>')
    return '<span class="orgs">' + ''.join(parts) + '</span>' if parts else ''


def page(title, description, path, prefix, body, scripts=False):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title>
<meta name="description" content="{h(description)}">
<link rel="canonical" href="{DOMAIN}/{h(path)}">
<link rel="icon" href="{prefix}mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}site.css">
{f'<script src="{prefix}site.js" defer></script>' if scripts else ''}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="shell top-inner">
  <a class="brand" href="{prefix}./"><img src="{prefix}mark.svg" width="30" height="30" alt=""> COOLGPU <span>/</span> RESEARCH</a>
  {link(REPO, 'GitHub ↗', 'github')}
</div></header>
{body}
<footer class="shell footer"><span>AWESOME KAGENT / A CURATED RESEARCH INDEX</span>
<div>{link(REPO + '/blob/main/LANDSCAPE.md', 'Collection rules')} · {link('https://arxiv.org/abs/2601.15727', 'Original survey')}</div></footer>
</body></html>
'''


def card(row, orgs):
    sid = slug(row['name'])
    code = META[row['track']][0]
    also = ' '.join(orgs[key]['name'] for key in row['org_ids'])
    return f'''<article class="card" data-search="{h(also + ' ' + row['track'] + ' ' + row['name'] + ' ' + row['section'] + ' ' + row['date'] + ' ' + row['note'])}">
<a class="work-link" href="works/{sid}/" aria-describedby="note-{sid}">
<span class="work-meta"><time datetime="{row['date']}">{row['date']}</time><span class="arrow" aria-hidden="true">↗</span></span>
<strong>{h(row['name'])}</strong>
<span class="section-label">{h(SHORT.get(row['section'], row['section']))}</span>
{marks(row, orgs, '')}</a>
<span class="work-note" id="note-{sid}">{h(row['note'])}</span></article>'''


def index(rows, orgs):
    counts = Counter(r['track'] for r in rows)
    buttons, lanes = [], []
    for track, (code, name) in META.items():
        buttons.append(f'<button type="button" data-filter="{code}" aria-pressed="false">{h(name)}</button>')
        cards = ''.join(card(r, orgs) for r in rows if r['track'] == track)
        lanes.append(f'''<section class="lane {code}" data-lane="{code}" aria-labelledby="track-{code}">
<header class="lane-head"><div class="mono">{'SYSTEMS' if code in ('model','infra') else 'KERNEL'} / {CODES.index(code)+1:02d}</div>
<h2 id="track-{code}">{h(name)}</h2><p>{h(TRACKS[track][2])} <span class="lane-count">{counts[track]}</span></p></header>
<div class="cards">{cards}</div></section>''')
    return page('Awesome KAgent | The landscape', 'A curated landscape of LLM-driven kernel, model and AI infrastructure optimization.', '', '', f'''
<main class="shell" id="main">
<section class="hero">
<div><div class="eyebrow"><span></span> THE OPTIMIZATION STACK</div>
<h1>Awesome <em>KAgent.</em></h1>
<p>From one GPU kernel to a model graph to the entire training or serving stack. Explore the research, tools, and benchmarks behind agent-driven optimization.</p></div>
<dl class="metrics"><div><dt>Indexed works</dt><dd>{len(rows):02}</dd></div>
<div><dt>Research tracks</dt><dd>{len(META):02}</dd></div>
<div><dt>Catalog snapshot</dt><dd><time datetime="{AS_OF}">{AS_OF}</time></dd></div></dl>
</section>
<div class="controls" hidden>
<label for="search">Search the landscape</label>
<div class="input-wrap"><span aria-hidden="true">⌕</span><input id="search" type="search" placeholder="Try KDA, NVIDIA, or serving"></div>
<div class="filters" role="group" aria-label="Filter by research track"><button type="button" data-filter="all" aria-pressed="true">All tracks</button>{''.join(buttons)}</div>
<p id="results" aria-live="polite">{len(rows)} works</p>
</div>
<p class="guide">中文导读：<a href="zh/tensorlean/" lang="zh-CN">TensorLean 与 GPU Kernel 形式化验证</a></p>
<p class="guide">EvoInf / Infinigence AI: {', '.join(link('works/' + slug(name) + '/', name) for name in EVOINF_PROJECTS[:3])}. Related edge runtime: {link('works/apxinf/', 'ApxInf')}.</p>
<p class="guide">Newest first within each track. Hover or focus for a summary; open a card for notes and references.</p>
<div class="empty" hidden>No matches. Try a different search or select All tracks.</div>
<div class="landscape">{''.join(lanes)}</div>
</main>
<div id="preview" role="presentation" aria-hidden="true" hidden></div>''', scripts=True)


def detail(row, orgs, extra, readme, peers):
    name, sid = row['name'], slug(row['name'])
    code, track = META[row['track']]
    refs = ''.join(f'<li>{link(url, label)}<small>{h(url.split("/")[2])}</small></li>'
                   for url, label in references(row, extra, readme))
    related = ''.join(f'<li>{link("../" + slug(r["name"]) + "/", r["name"])}</li>' for r in peers)
    ecosystem = ''
    if name in EVOINF_PROJECTS:
        links = ''.join(f'<li>{link("../" + slug(peer) + "/", peer)}</li>'
                        for peer in EVOINF_PROJECTS if peer != name)
        ecosystem = ('<section class="panel"><h2>EvoInf ecosystem</h2>'
                     '<p>EvoInf is the community. ApxInf is a related edge runtime.</p>'
                     f'<ul class="related">{links}</ul></section>')
    return page(f'{name} | Awesome KAgent', row['note'], f'works/{sid}/', '../../', f'''
<main class="shell detail {code}" id="main">
<nav aria-label="Breadcrumb" class="crumb">{link('../../', 'Landscape')} <span aria-hidden="true">/</span> {link('../../#track-' + code, track)}</nav>
<header class="detail-hero"><div class="eyebrow"><span></span>{h(row['section'])}</div><h1>{h(name)}</h1>
<p>{h(row['note'])}</p>{marks(row, orgs, '../../', full=True)}</header>
<div class="detail-grid">
<div>
<section class="panel"><h2>What this work contributes</h2><p>{h(extra['contribution'])}</p></section>
<section class="panel"><h2>How to read the evidence</h2><p>{h(extra['evidence'])}</p><p class="reading-rule">{h(READ[row['track']])}</p></section>
<section class="panel"><h2>References</h2><ul class="references">{refs}</ul></section>
</div>
<aside><section class="panel"><h2>Catalog notes</h2><dl class="facts">
<dt>Catalog date</dt><dd><time datetime="{row['date']}">{row['date']}</time></dd>
<dt>Track</dt><dd>{h(track)}</dd><dt>Focus</dt><dd>{h(row['section'])}</dd>
<dt>Organizations</dt><dd>{marks(row, orgs, '../../', full=True) or 'Not listed'}</dd>
</dl><p class="reading-rule">The catalog date marks the first public release or the indicated revision. Organization credits list selected lead contributors, not all affiliations.</p></section>
{ecosystem}<section class="panel"><h2>In the same track</h2><ul class="related">{related}</ul></section></aside>
</div></main>''')


def build(output):
    orgs = load_organizations()
    rows = load_rows(orgs)
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    details = item_details()
    expected = {r['name'] for r in rows}
    if expected != details.keys():
        raise ValueError('Detail data mismatch, missing/extra: ' + str(expected ^ details.keys()))
    if len({slug(r['name']) for r in rows}) != len(rows):
        raise ValueError('Work URL collision')
    for item in details.values():
        if not (item['contribution'] and item['evidence']):
            raise ValueError(f"Missing detail copy for {item['name']}")
        if bool(item['reference']) != bool(item['reference_label']) or (
            item['reference'] and not re.fullmatch(r'https://[^\s<>]+', item['reference'])
        ):
            raise ValueError(f"Invalid supplemental reference for {item['name']}")
    output.mkdir(parents=True, exist_ok=True)
    def write(relative, content):
        path = output / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
    # Remove obsolete generated work/asset paths after validating input.
    for path in ('works', 'marks'):
        if (output / path).is_dir():
            shutil.rmtree(output / path)
    write('.nojekyll', '')
    write('index.html', index(rows, orgs))
    for name in ('site.css', 'site.js', 'mark.svg'):
        shutil.copyfile(ROOT / 'site' / name, output / name)
    for key, org in orgs.items():
        if org['mark'] and any(key in r['org_ids'] for r in rows):
            (output / 'marks').mkdir(exist_ok=True)
            shutil.copyfile(ROOT / f'img/organization-marks/{key}.png', output / f'marks/{key}.png')
    for row in rows:
        peers = sorted((r for r in rows if r is not row and r['track'] == row['track']),
                       key=lambda r: (r['section'] == row['section'], r['date']), reverse=True)[:4]
        write(f"works/{slug(row['name'])}/index.html", detail(row, orgs, details[row['name']], readme, peers))
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'<url><loc>{DOMAIN}/{p}</loc></url>\n'
                    for p in ['', 'zh/tensorlean/', *(f"works/{slug(r['name'])}/" for r in rows)])
          + '</urlset>\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'docs')
    build(parser.parse_args().output)
