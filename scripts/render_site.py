#!/usr/bin/env python3
"""Build the static GitHub Pages site from the same data as the SVG maps."""
import argparse
from collections import Counter
import csv
from html import escape as h
import json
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
ZH_TRACK = dict(zip(TRACKS, (
    '算子模型训练', '算子 Agent', '数据集与算子库', '算子评测与验证', '模型级优化', '端到端 AI 基础设施',
)))
ZH_FOCUS = {
    'SFT': '监督微调', 'RL': '强化学习', 'Learning Mechanisms': '搜索与学习机制',
    'External Memory / Experience / Skill Management': '外部记忆、经验与技能',
    'Hardware Profiling Integration': '硬件性能分析', 'Compiler-Agent Co-Design': '编译器与 Agent 协同设计',
    'Multi-Agent Orchestration': '多 Agent 编排', 'Structured Datasets': '结构化数据集',
    'Operator and Kernel Libraries': '算子与内核库',
    'Domain-Specific Languages and Emerging Abstractions': '领域专用语言和新抽象',
    'Benchmarks': '基准与验证', 'Graph Compilation and Fusion': '图编译与融合',
    'Model Strategies': '模型优化策略', 'Serving Systems': '推理服务系统',
    'Training Systems': '训练系统', 'Production Feedback': '生产环境反馈',
    'Infrastructure Benchmarks': '系统级基准',
}
READ = dict(zip(TRACKS, (
    '对比延迟之前，先看执行奖励、数据来源和正确率，并确认测试任务与设备是否独立于训练。',
    '看清候选生成、正确性检查、计时与晋级的闭环。比较最佳内核时，也要对齐搜索预算和总耗时。',
    '先确认资源是任务定义、实现、轨迹还是算子库。公开可用不代表被用作训练数据。',
    '核对基线、输入分布、容差和计时方法。固定测试集上的结果不自动覆盖其他输入。',
    '在相同精度、批大小、上下文和质量下比较整个区域或模型步骤；单算子加速不等于端到端提速。',
    '先对齐系统和负载，再比较吞吐、延迟或达到同等质量的时间。区分诊断工具、基准与部署收益。',
)))

REF_ZH = {'Primary reference': '首要资料', 'Source code': '源代码', 'Paper': '论文',
          'Engineering article': '工程文章', 'Project resource': '配套资料', 'Organization attribution': '机构归属'}
REF_ZH.update({
    'EngineTailor paper and original artifacts': 'EngineTailor 论文与原始材料',
    'Evaluation: time to target and serving throughput': '评测：达标时间与服务吞吐',
    'GLM-5.3-NVFP4 plugin benchmark': 'GLM-5.3-NVFP4 插件基准',
    'GitHub v0.1.1 and reference timings': 'GitHub v0.1.1 与参考计时',
    'Inkling-2-Mini port status': 'Inkling-2-Mini 移植进度',
    'KDA repository and KDA² case study': 'KDA 仓库与 KDA² 案例',
    'KernelForge backend documentation': 'KernelForge 后端文档',
    'Open-source engine and artifacts': '引擎源码和复现材料',
    'Original KForge paper': 'KForge 原始论文',
    'Paper: PlanDSL and A800/H100 experiments': '论文：PlanDSL 与 A800/H100 实验',
    'Parent Hyperloom project': '上游 Hyperloom 项目',
    'Public benchmark runs': '公开评测记录',
    'Source, specifications and proof artifacts': '源码、规格与证明产物',
})
ART_LICENSE = {'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/'}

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


def page(title, description, path, prefix, body, scripts=False, lang="en"):
    zh = lang == "zh-CN"
    return f'''<!doctype html>
<html lang="{h(lang)}">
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
<a class="skip" href="#main">{'跳到正文' if zh else 'Skip to content'}</a>
<header class="top"><div class="shell top-inner">
  <a class="brand" href="{prefix}./"><img src="{prefix}mark.svg" width="30" height="30" alt=""> COOLGPU <span>/</span> RESEARCH</a>
  {link(REPO, 'GitHub ↗', 'github')}
</div></header>
{body}
<footer class="shell footer"><span>{'AWESOME KAGENT / 研究工作索引' if zh else 'AWESOME KAGENT / A CURATED RESEARCH INDEX'}</span>
<div>{link(REPO + '/blob/main/LANDSCAPE.md', ('收录规则' if zh else 'Collection rules'))} · {link('https://arxiv.org/abs/2601.15727', ('原始综述' if zh else 'Original survey'))}</div></footer>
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


def load_chinese(names):
    path = ROOT / 'data' / 'work-details.zh.json'
    zh = json.loads(path.read_text(encoding='utf-8'))
    if zh.keys() != names:
        raise ValueError(f"中文详情与图谱条目不一致：{zh.keys() ^ names}")
    for name, item in zh.items():
        for k in ('summary', 'contribution', 'evidence', 'design'):
            if not isinstance(item.get(k), str) or not re.search(r'[\u3400-\u9fff]', item[k]):
                raise ValueError(f"Missing Chinese field {name}: {k}")
        if item.get('kind') not in ('process', 'components'):
            raise ValueError(f'Invalid diagram type: {name}')
        nodes = item.get('flow')
        if not isinstance(nodes, list) or not 3 <= len(nodes) <= 6 or not all(
            isinstance(x, str) and x.strip() and len(x) <= 42 for x in nodes
        ) or len(nodes) != len(set(nodes)):
            raise ValueError(f'Invalid diagram nodes: {name}')
        if not re.fullmatch(r'https://[^\s<>]+', item.get('source', '')):
            raise ValueError(f'Invalid diagram source: {name}')
        art = item.get('original', [])
        if not isinstance(art, list) or len(art) > 2:
            raise ValueError(f'At most 2 originals alongside the redraw: {name}')
        for image in art:
            if (not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.(png|webp|jpg)', image.get('file', ''))
                or image.get('license') not in ART_LICENSE
                or not re.fullmatch(r'https://[^\s<>]+', image.get('source', ''))
                or not all(image.get(k) for k in ('credit', 'alt', 'caption'))
                or not (ROOT / 'site' / 'work-figures' / image['file']).is_file()):
                raise ValueError(f'Unattributed figure or missing file: {name}')
    return zh


def design_panel(name, item):
    seq = item['kind'] == 'process'
    tag = 'ol' if seq else 'ul'
    nodes = ''.join(f'<li><span aria-hidden="true">{i:02}</span><b>{h(v)}</b></li>'
                    for i, v in enumerate(item['flow'], start=1))
    originals = ''
    for image in item.get('original', []):
        originals += (f'<figure class="original-figure"><img src="../../work-figures/{h(image["file"])}" '
                      f'alt="{h(image["alt"])}" loading="lazy"><figcaption>{h(image["caption"])} '
                      f'{link(image["source"], "原图", "figure-source")} · {h(image["credit"])} · '
                      f'{link(ART_LICENSE[image["license"]], image["license"])}'
                      f'</figcaption></figure>')
    return f'''<section class="panel" id="design"><h2>核心设计</h2>
<figure class="work-diagram">
<{tag} class="diagram-nodes {'sequence' if seq else 'components'}" style="--nodes:{len(item['flow'])}" aria-label="{'流程步骤' if seq else '核心组件'}">{nodes}</{tag}>
<figcaption>据资料重绘 · {link(item["source"], "查阅图示来源", "figure-source")}</figcaption>
</figure>
<p>{h(item['design'])}</p>{originals}
</section>'''


def detail(row, orgs, extra, readme, peers, zh):
    name, sid = row['name'], slug(row['name'])
    code, _ = META[row['track']]
    refs = ''.join(f'<li>{link(url, REF_ZH.get(label, "补充资料"))}<small>{h(url.split("/")[2])}</small></li>'
                   for url, label in references(row, extra, readme))
    related = ''.join(f'<li>{link("../" + slug(r["name"]) + "/", r["name"])}</li>' for r in peers)
    ecosystem = ''
    if name in EVOINF_PROJECTS:
        links = ''.join(f'<li>{link("../" + slug(peer) + "/", peer)}</li>'
                        for peer in EVOINF_PROJECTS if peer != name)
        ecosystem = ('<section class="panel"><h2>EvoInf 社区项目</h2>'
                     '<p>EvoInf 是社区名称，ApxInf 是相关的端侧引擎。</p>'
                     f'<ul class="related">{links}</ul></section>')
    focus = ZH_FOCUS[row['section']]
    return page(f'{name}｜Awesome KAgent', zh['summary'], f'works/{sid}/', '../../', f'''
<main class="shell detail {code}" id="main">
<nav aria-label="面包屑导航" class="crumb">{link('../../', '返回图谱')} <span aria-hidden="true">/</span> {link('../../#track-' + code, ZH_TRACK[row['track']])}</nav>
<header class="detail-hero"><div class="eyebrow"><span></span>{h(focus)}</div><h1>{h(name)}</h1>
<p>{h(zh['summary'])}</p>{marks(row, orgs, '../../', full=True)}</header>
<div class="detail-grid">
<div>
<section class="panel"><h2>主要贡献</h2><p>{h(zh['contribution'])}</p></section>
{design_panel(name, zh)}
<section class="panel"><h2>如何解读证据</h2><p>{h(zh['evidence'])}</p><p class="reading-rule">{h(READ[row['track']])}</p></section>
<section class="panel"><h2>参考资料</h2><ul class="references">{refs}</ul></section>
</div>
<aside><section class="panel"><h2>收录信息</h2><dl class="facts">
<dt>时间</dt><dd><time datetime="{row['date']}">{row['date']}</time></dd>
<dt>类别</dt><dd>{h(ZH_TRACK[row['track']])}</dd><dt>方向</dt><dd>{h(focus)}</dd>
<dt>机构</dt><dd>{marks(row, orgs, '../../', full=True) or '未列出'}</dd>
</dl><p class="reading-rule">时间为首次公开或注明的修订日期。机构仅列代表性贡献方。</p></section>
{ecosystem}<section class="panel"><h2>同方向工作</h2><ul class="related">{related}</ul></section></aside>
</div></main>''', lang='zh-CN')


def build(output):
    orgs = load_organizations()
    rows = load_rows(orgs)
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    details = item_details()
    expected = {r['name'] for r in rows}
    zh = load_chinese(expected)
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
    for path in ('works', 'marks', 'work-figures'):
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
    for entry in zh.values():
        for image in entry.get('original', []):
            (output / 'work-figures').mkdir(exist_ok=True)
            shutil.copyfile(ROOT / 'site' / 'work-figures' / image['file'],
                            output / 'work-figures' / image['file'])
    for row in rows:
        peers = sorted((r for r in rows if r is not row and r['track'] == row['track']),
                       key=lambda r: (r['section'] == row['section'], r['date']), reverse=True)[:4]
        write(f"works/{slug(row['name'])}/index.html", detail(row, orgs, details[row['name']], readme, peers, zh[row['name']]))
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'<url><loc>{DOMAIN}/{p}</loc></url>\n'
                    for p in ['', 'zh/tensorlean/', *(f"works/{slug(r['name'])}/" for r in rows)])
          + '</urlset>\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'docs')
    build(parser.parse_args().output)
