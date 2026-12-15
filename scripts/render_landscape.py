#!/usr/bin/env python3
"""Render the curated landscape and synchronize generated README sections."""
import argparse
from base64 import b64encode
import csv
from pathlib import Path
import re
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parents[1]
AS_OF = "2026-12-15"
TRACKS = {
    "LLM4Kernel": ("#1748a0", "#e9f1ff", "Model post-training"),
    "Agent4Kernel": ("#a82b41", "#fcecf0", "Search, memory and profiling"),
    "Datasets": ("#8b4a05", "#fff4e1", "Corpora and source material"),
    "Benchmarks": ("#613599", "#f2ebff", "Tasks and verification"),
    "Model Optimization": ("#086061", "#e4f4f1", "Graphs, fusion and model execution"),
    "End-to-End AI Infra": ("#424680", "#eff0fb", "Serving, training and system evaluation"),
}
FIGURES = {
    "kernel-landscape.svg": (
        ("LLM4Kernel", "Agent4Kernel", "Datasets", "Benchmarks"),
        "LLM-driven kernel generation",
        "Four tracks from post-training to real-workload evaluation",
        "01 / KERNEL LANDSCAPE",
    ),
    "systems-landscape.svg": (
        ("Model Optimization", "End-to-End AI Infra"),
        "From models to AI infrastructure",
        "Agentic optimization, compiler comparators and benchmarks",
        "02 / SYSTEMS LANDSCAPE",
    ),
}
HEADINGS = {
    "SFT": "## SFT", "RL": "## RL",
    "Learning Mechanisms": "## **Learning Mechanisms**",
    "External Memory / Experience / Skill Management":
        "## **External Memory / Experience / Skill Management**",
    "Hardware Profiling Integration": "## **Hardware Profiling Integration**",
    "Compiler-Agent Co-Design": "## Compiler-Agent Co-Design",
    "Multi-Agent Orchestration": "## **Multi-Agent Orchestration**",
    "Structured Datasets": "## Structured Datasets ",
    "Benchmarks": "# Benchmarks",
    "Graph Compilation and Fusion": "## Graph Compilation and Fusion",
    "Serving Systems": "## Serving Systems",
    "Training Systems": "## Training Systems",
    "Production Feedback": "## Production Feedback",
    "Infrastructure Benchmarks": "## Infrastructure Benchmarks",
}
SHORT = {
    "Learning Mechanisms": "Search & learning",
    "External Memory / Experience / Skill Management": "Memory & skills",
    "Hardware Profiling Integration": "Hardware profiling",
    "Compiler-Agent Co-Design": "Compiler co-design",
    "Multi-Agent Orchestration": "Multi-agent",
    "Structured Datasets": "Structured corpus",
    "Operator and Kernel Libraries": "Kernel library",
    "Domain-Specific Languages and Emerging Abstractions": "DSL resource",
    "Benchmarks": "Evaluation",
    "Graph Compilation and Fusion": "Model graph & fusion",
    "Model Strategies": "Model acceleration",
    "Serving Systems": "Serving stack",
    "Training Systems": "Training stack",
    "Production Feedback": "Production profiling",
    "Infrastructure Benchmarks": "System benchmark",
}

def load_organizations():
    with (ROOT / "data/organizations.tsv").open(encoding="utf-8", newline="") as f:
        orgs = {}
        for org in csv.DictReader(f, delimiter="\t"):
            key, label, name, home, asset = (
                org[k] for k in ("id", "label", "name", "homepage", "logo_source")
            )
            asset = "" if asset == "-" else asset
            if (not re.fullmatch(r"[a-z][a-z0-9-]*", key) or key in orgs
                or not label or len(label) > 21 or not name
                or not re.fullmatch(r"https://[^\s<>]+", home)
                or (asset and not re.fullmatch(r"https://[^\s<>]+", asset))):
                raise ValueError(f"Invalid organization: {org}")
            mark = ROOT / f"img/organization-marks/{key}.png"
            if mark.is_file() != bool(asset):
                raise ValueError(f"Logo/source mismatch for {key}")
            org["mark"] = ""
            if asset:
                image = mark.read_bytes()
                if (len(image) < 33 or len(image) > 24576
                    or image[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR"
                    or image[16:24] != b"\x00\x00\x00H\x00\x00\x00H"):
                    raise ValueError(f"Expected 72×72 PNG (at most 24 KiB): {mark}")
                org["mark"] = b64encode(image).decode("ascii")
            orgs[key] = org
    return orgs

def load_rows(orgs):
    with (ROOT / "data/kernel-landscape.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    seen = set()
    for row in rows:
        track, section, date, name, url, note, status = (
            row[k] for k in ("track", "section", "date", "name", "url", "note", "status")
        )
        ids = row["organizations"].split(";") if row["organizations"] else []
        source = row["attribution_source"]
        if (len(ids) != len(set(ids)) or len(ids) > 2 or any(k not in orgs for k in ids)
            or bool(ids) != bool(source)
            or (source and not re.fullmatch(r"https://[^\s<>]+", source))):
            raise ValueError(f"Invalid organization attribution: {row}")
        row["org_ids"] = ids
        if (
            not all((section, name, note))
            or track not in TRACKS
            or not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", date)
            or date > AS_OF[:7]
            or not re.fullmatch(r"https://[^\s<>]+", url)
            or status not in {"historical", "added", "revision"}
            or name.casefold() in seen
        ):
            raise ValueError(f"Invalid or duplicate landscape row: {row}")
        seen.add(name.casefold())
    return sorted(rows, key=lambda row: (row["date"], row["name"].casefold()), reverse=True)

def figure(rows, orgs, track_ids, title, summary, kicker):
    rows = [r for r in rows if r["track"] in track_ids]
    left, gap = 144, 16
    col = 296 if len(track_ids) == 4 else 414
    width = left + len(track_ids) * (col + gap) - 12
    right = width - 20
    bands = [
        ("2026", "DEC", lambda d: d == "2026-12"),
        ("2026", "OCT–NOV", lambda d: "2026-10" <= d <= "2026-11"),
        ("2026", "JUL–SEP", lambda d: "2026-07" <= d <= "2026-09"),
        ("2026", "JAN–JUN", lambda d: "2026-01" <= d <= "2026-06"),
        ("2025", "JAN–DEC", lambda d: d.startswith("2025")),
        ("EARLIER", "≤ 2024", lambda d: d < "2025"),
    ]
    groups = [
        (year, label, {t: [r for r in rows if r["track"] == t and includes(r["date"])]
                       for t in track_ids})
        for year, label, includes in bands
    ]
    groups = [(year, label, group) for year, label, group in groups if any(group.values())]
    assert sum(len(items) for _, _, group in groups for items in group.values()) == len(rows)
    row_step = 65
    def band_height(group):
        return 17 + max(map(len, group.values())) * row_step
    top = 193
    total = top + sum(band_height(group) for _, _, group in groups) + 72
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {total}" width="{width}" height="{total}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title>',
        '<desc id="desc">Color-coded timelines group selected works by publication month, '
        'with the newest work at the top. Each card lists selected lead institutions or project maintainers; '
        'names without marks use text. Text and sources are also in the repository README and TSV.</desc>',
        '<defs>',
    ]
    used = {key for row in rows for key in row["org_ids"]}
    for key in sorted(used):
        if orgs[key]["mark"]:
            out.append(f'<image id="mark-{key}" width="19" height="19" '
                       f'xlink:href="data:image/png;base64,{orgs[key]["mark"]}"/>')
    out += [
        '</defs>',
        '<g font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{width}" height="{total}" fill="#f6f8fc" rx="18"/>',
        f'<rect width="{width}" height="119" fill="#122239" rx="18"/>',
        f'<rect y="94" width="{width}" height="25" fill="#122239"/>',
    ]
    def write(x, y, s, size=17, fill="#172539", bold=False):
        out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}"'
                   f' font-weight="{700 if bold else 400}">{escape(s)}</text>')
    write(26, 32, kicker, 15, "#a8c9f7", True)
    write(26, 76, title, 39 if len(track_ids) == 4 else 36, "#ffffff", True)
    write(27, 102, summary, 17, "#d5e1f2")
    write(width - 230, 43, "LITERATURE SNAPSHOT", 14, "#a8c9f7", True)
    write(width - 230, 76, AS_OF, 24, "#ffffff", True)
    write(26, 157, "PERIOD", 14, "#3f526b", True)
    write(26, 177, "Newest first", 13, "#465a74")
    for i, track in enumerate(track_ids):
        color, _, subtitle = TRACKS[track]
        x = left + i * (col + gap)
        out.append(f'<rect x="{x}" y="132" width="{col}" height="52" rx="8" fill="{color}"/>')
        write(x + 16, 154, track, 20, "#ffffff", True)
        write(x + 16, 174, subtitle, 13, "#ffffff")
        out.append(f'<path d="M {x+14} 193 V {total-78}" stroke="{color}" stroke-width="3" opacity=".34"/>')
    y = top
    for year, label, group in groups:
        out.append(f'<path d="M 25 {y} H {right}" stroke="#d5dfeb" stroke-dasharray="5 6"/>')
        write(26, y + 23, year, 16, "#283e56", True)
        write(26, y + 43, label, 13, "#435a73")
        for i, (track, items) in enumerate(group.items()):
            x = left + i * (col + gap)
            color, tint, _ = TRACKS[track]
            for j, row in enumerate(items):
                yy = y + 7 + row_step * j
                new = row["status"] != "historical"
                out.append(f'<a xlink:href={quoteattr(row["url"])}>')
                names = "; ".join(orgs[key]["name"] for key in row["org_ids"])
                credit = f" | Selected organizations: {names}" if names else ""
                out.append(f'<title>{escape(row["name"] + " — " + row["note"] + credit)}</title>')
                out.append(f'<path d="M {x+14} {yy+19} H {x+27}" stroke="{color}" stroke-width="1.5"/>')
                out.append(f'<circle cx="{x+14}" cy="{yy+19}" r="4" stroke="{color}" '
                           f'stroke-width="1.5" fill="{color if new else "#f6f8fc"}"/>')
                out.append(f'<rect x="{x+26}" y="{yy}" width="{col-29}" height="58" rx="6" '
                           f'fill="{tint if new else "#ffffff"}" stroke="{color}" stroke-opacity=".3"/>')
                write(x + 37, yy + 17, row["name"], 15, color, True)
                section = SHORT.get(row["section"], row["section"])
                write(x + 37, yy + 33, f'{row["date"]}  ·  {section}', 12, "#394d65")
                xx = x + 37
                for key in row["org_ids"]:
                    org = orgs[key]
                    off = 0
                    if org["mark"]:
                        out.append(f'<rect x="{xx}" y="{yy+37}" width="20" height="20" rx="3" fill="#ffffff"/>')
                        out.append(f'<use xlink:href="#mark-{key}" x="{xx+.5}" y="{yy+37.5}"/>')
                        off = 24
                    write(xx + off, yy + 51, org["label"], 11, "#394d65", True)
                    xx += 128
                if not row["org_ids"]:
                    write(xx, yy + 51, "Institution not verified", 11.5, "#536478")
                out.append('</a>')
        y += band_height(group)
    out.append(f'<path d="M 25 {y} H {right}" stroke="#d5dfeb"/>')
    write(26, y + 23, "FILLED  /  ADDED OR REVISED FOR THIS FORK", 13, "#243951", True)
    write(26, y + 44, "Month = first public source unless a revision is marked. Bands are categorical, not to scale.", 13)
    write(26, y + 62, "Selected institutions or maintainers only. Names without icons have no verified mark.", 13)
    footer = ("Source taxonomy: Yu et al. (arXiv:2601.15727)"
              if "LLM4Kernel" in track_ids else "Scope extension by this fork")
    write(width - 347, y + 62, footer, 13)
    out += ['</g>', '</svg>']
    return "\n".join(out) + "\n"

def update_readme(text, rows):
    unexpected = {r["section"] for r in rows if r["status"] == "added"} - HEADINGS.keys()
    if unexpected:
        raise ValueError(f"Missing README section mapping: {sorted(unexpected)}")
    for section, heading in HEADINGS.items():
        items = [r for r in rows if r["section"] == section and r["status"] == "added"]
        lines = [
            f'- **{r["date"]}** — [{r["name"]}]({r["url"]}). {r["note"]}'
            for r in items
        ]
        key = re.sub(r"[^a-z0-9]+", "-", section.lower()).strip("-")
        start, end = f"<!-- BEGIN additions:{key} -->", f"<!-- END additions:{key} -->"
        block = "\n".join([start, *lines, end])
        if start in text:
            text = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
        elif text.splitlines().count(heading) == 1:
            text = text.replace("\n" + heading + "\n", "\n" + heading + "\n\n" + block + "\n", 1)
        else:
            raise ValueError(f"Cannot locate unique heading: {heading!r}")
    return text

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files are stale")
    args = parser.parse_args()
    orgs = load_organizations()
    rows = load_rows(orgs)
    readme = ROOT / "README.md"
    outputs = {
        **{ROOT / "img" / filename: figure(rows, orgs, *config)
           for filename, config in FIGURES.items()},
        readme: update_readme(readme.read_text(encoding="utf-8"), rows),
    }
    stale = []
    for path, expected in outputs.items():
        if args.check:
            if not path.exists() or path.read_bytes() != expected.encode():
                stale.append(path.relative_to(ROOT))
        else:
            path.write_bytes(expected.encode())
    if stale:
        parser.exit(1, f"Stale generated files: {', '.join(map(str, stale))}\n")
    print(f"{len(rows)} timeline entries; "
          f"{sum(r['status'] == 'added' for r in rows)} new contributions; "
          f"{sum(r['status'] == 'revision' for r in rows)} revisions.")

if __name__ == "__main__":
    main()
