#!/usr/bin/env python3
"""Render the curated landscape and synchronize generated README sections."""
import argparse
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
}
HEADINGS = {
    "SFT": "## SFT", "RL": "## RL",
    "Learning Mechanisms": "## **Learning Mechanisms**",
    "External Memory / Experience / Skill Management":
        "## **External Memory / Experience / Skill Management**",
    "Hardware Profiling Integration": "## **Hardware Profiling Integration**",
    "Multi-Agent Orchestration": "## **Multi-Agent Orchestration**",
    "Structured Datasets": "## Structured Datasets ",
    "Benchmarks": "# Benchmarks",
}
SHORT = {
    "Learning Mechanisms": "Search & learning",
    "External Memory / Experience / Skill Management": "Memory & skills",
    "Hardware Profiling Integration": "Hardware profiling",
    "Multi-Agent Orchestration": "Multi-agent",
    "Structured Datasets": "Structured corpus",
    "Operator and Kernel Libraries": "Kernel library",
    "Domain-Specific Languages and Emerging Abstractions": "DSL resource",
    "Benchmarks": "Evaluation",
}

def load_rows():
    with (ROOT / "data/kernel-landscape.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    seen = set()
    for row in rows:
        track, section, date, name, url, note, status = (
            row[k] for k in ("track", "section", "date", "name", "url", "note", "status")
        )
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

def figure(rows):
    width, left, gap, col = 1380, 144, 16, 296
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
                       for t in TRACKS})
        for year, label, includes in bands
    ]
    assert sum(len(items) for _, _, group in groups for items in group.values()) == len(rows)
    def band_height(group):
        return 17 + max(map(len, group.values())) * 46
    top = 193
    total = top + sum(band_height(group) for _, _, group in groups) + 58
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {total}" width="{width}" height="{total}" role="img" aria-labelledby="title desc">',
        '<title id="title">The LLM-driven kernel landscape</title>',
        '<desc id="desc">Four color-coded timelines group selected works by publication month, '
        'with the newest work at the top. Text and sources are also in the repository README and TSV.</desc>',
        '<g font-family="DejaVu Sans, Arial, sans-serif">',
        f'<rect width="{width}" height="{total}" fill="#f6f8fc" rx="18"/>',
        '<rect width="1380" height="119" fill="#122239" rx="18"/>',
        '<rect y="94" width="1380" height="25" fill="#122239"/>',
    ]
    def write(x, y, s, size=17, fill="#172539", bold=False):
        out.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}"'
                   f' font-weight="{700 if bold else 400}">{escape(s)}</text>')
    write(26, 32, "RESEARCH LANDSCAPE  /  SELECTED MILESTONES", 15, "#a8c9f7", True)
    write(26, 76, "LLM-driven kernel generation", 39, "#ffffff", True)
    write(27, 102, "Four tracks from model training to real-workload evaluation", 17, "#d5e1f2")
    write(1150, 43, "LITERATURE SNAPSHOT", 14, "#a8c9f7", True)
    write(1150, 76, AS_OF, 24, "#ffffff", True)
    write(26, 157, "PERIOD", 14, "#3f526b", True)
    write(26, 177, "Newest first", 13, "#465a74")
    for i, (track, (color, tint, subtitle)) in enumerate(TRACKS.items()):
        x = left + i * (col + gap)
        out.append(f'<rect x="{x}" y="132" width="{col}" height="52" rx="8" fill="{color}"/>')
        write(x + 16, 154, track, 20, "#ffffff", True)
        write(x + 16, 174, subtitle, 13, "#ffffff")
        out.append(f'<path d="M {x+14} 193 V {total-64}" stroke="{color}" stroke-width="3" opacity=".34"/>')
    y = top
    for year, label, group in groups:
        out.append(f'<path d="M 25 {y} H 1360" stroke="#d5dfeb" stroke-dasharray="5 6"/>')
        write(26, y + 23, year, 16, "#283e56", True)
        write(26, y + 43, label, 13, "#435a73")
        for i, (track, items) in enumerate(group.items()):
            x = left + i * (col + gap)
            color, tint, _ = TRACKS[track]
            for j, row in enumerate(items):
                yy = y + 7 + 46 * j
                new = row["status"] != "historical"
                out.append(f'<a xlink:href={quoteattr(row["url"])}>')
                out.append(f'<title>{escape(row["name"] + " — " + row["note"])}</title>')
                out.append(f'<path d="M {x+14} {yy+19} H {x+27}" stroke="{color}" stroke-width="1.5"/>')
                out.append(f'<circle cx="{x+14}" cy="{yy+19}" r="4" stroke="{color}" '
                           f'stroke-width="1.5" fill="{color if new else "#f6f8fc"}"/>')
                out.append(f'<rect x="{x+26}" y="{yy}" width="{col-29}" height="40" rx="6" '
                           f'fill="{tint if new else "#ffffff"}" stroke="{color}" stroke-opacity=".3"/>')
                write(x + 37, yy + 17, row["name"], 15, color, True)
                section = SHORT.get(row["section"], row["section"])
                write(x + 37, yy + 33, f'{row["date"]}  ·  {section}', 12, "#394d65")
                out.append('</a>')
        y += band_height(group)
    out.append(f'<path d="M 25 {y} H 1360" stroke="#d5dfeb"/>')
    write(26, y + 23, "FILLED  /  ADDED OR REVISED FOR THIS FORK", 13, "#243951", True)
    write(26, y + 44, "Month = first public source unless a revision is marked. Bands are categorical, not to scale.", 13)
    write(1033, y + 44, "Source taxonomy: Yu et al. (arXiv:2601.15727)", 13)
    out += ['</g>', '</svg>']
    return "\n".join(out) + "\n"

def update_readme(text, rows):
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
    rows = load_rows()
    readme = ROOT / "README.md"
    outputs = {
        ROOT / "img/kernel-landscape.svg": figure(rows),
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
          f"{sum(r['status'] == 'revision' for r in rows)} revision.")

if __name__ == "__main__":
    main()
