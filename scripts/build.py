"""Draws the pictures of the README and updates its numbers. Runs every night, needs only Python.

    python scripts/build.py               reads the numbers from GitHub
    python scripts/build.py data.json     reads them from a file that holds what fetch() returns

The name is drawn with the font Krona One (OFL), the icons are from Simple Icons (CC0).
"""

import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

USER = "Ayush21-AI"
SINCE = "2026-12-01"
ROOT = Path(__file__).resolve().parent.parent
TITLE = ["Agentic AI, Data Engineering", "and Software Backend Engineer"]
LANGUAGES = "Scala, Python and SQL"

# How a project is called in the picture, and its area. A project that is not here gets its own name, in grey.
PROJECTS = {
    "llm4s/llm4s": ("LLM4S", "ai"),
    "apache/sedona": ("Apache Sedona", "data"),
    "com-vitthalmirji/toon4s": ("toon4s", "ai"),
    "scalameta/metals": ("Metals", "software"),
    "apache/iceberg-python": ("PyIceberg", "data"),
    "softwaremill/tapir": ("tapir", "software"),
    "softwaremill/ox": ("Ox", "software"),
    "disneystreaming/smithy4s": ("smithy4s", "software"),
    "softwaremill/sttp-ai": ("sttp-ai", "ai"),
    "playframework/playframework": ("Play", "software"),
    "apache/rocketmq": ("Apache RocketMQ", "data"),
    "a2aproject/a2a-java": ("A2A Java SDK", "ai"),
}

THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "line": "#d1d9e0",
              "ai": "#c8321f", "software": "#b58100", "data": "#1b7291", "other": "#59636e"},
    "dark": {"text": "#e6edf3", "muted": "#9198a1", "line": "#30363d",
             "ai": "#ff6b57", "software": "#e3b341", "data": "#4db5d6", "other": "#9198a1"},
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def search(query):
    """Every issue or pull request that matches."""
    found, page = [], 1
    while True:
        params = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page, "sort": "created", "order": "asc"})
        request = urllib.request.Request(f"https://api.github.com/search/issues?{params}")
        request.add_header("Accept", "application/vnd.github+json")
        if os.environ.get("GITHUB_TOKEN"):
            request.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.load(response)
        if body["incomplete_results"]:
            sys.exit("GitHub returned incomplete results, nothing changed")
        found += body["items"]
        if not body["items"] or len(found) >= min(body["total_count"], 1000):
            return found
        page += 1


def fetch():
    """The numbers of the page, for work in other people's repositories."""
    merged = search(f"author:{USER} is:pr is:merged merged:>={SINCE} -user:{USER}")
    issues = search(f"author:{USER} is:issue created:>={SINCE} -user:{USER}")
    return {"merged": Counter(i["repository_url"].split("/repos/")[1] for i in merged),
            "issues": len(issues),
            "resolved": sum(i["state_reason"] == "completed" for i in issues)}


def svg(width, height, theme, label, body):
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{html.escape(label)}">
<style>
text{{font-family:{SANS};fill:{c['text']}}}
.m{{fill:{c['muted']}}}
.ai{{fill:{c['ai']}}}.software{{fill:{c['software']}}}.data{{fill:{c['data']}}}.other{{fill:{c['other']}}}
.b{{animation:read 9s linear infinite}}
@keyframes read{{0%,5%,100%{{opacity:1}}2.5%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}
</style>
{body}
</svg>
"""


def log(lanes, theme, narrow):
    """The name, and under it one lane per project with one block per merged pull request."""
    c, name = THEMES[theme], (ROOT / "scripts/name.path").read_text().strip()
    width, left, count_space = (440, 0, 34) if narrow else (880, 158, 44)
    lane, top = (48, 194) if narrow else (34, 188)
    pitch = min(14, (width - left - count_space) / max(n for _, _, n in lanes))
    gap = 3 if pitch > 9 else 2
    parts = [f'<path transform="translate(-0.6 {54 if narrow else 62}) scale({0.88 if narrow else 1.16})" fill="{c["text"]}" d="{name}"/>',
             *(f'<text x="0" y="{y}" font-size="{size}"{look}>{line}</text>' for y, size, look, line in
               ([(98, 19, "", TITLE[0]), (122, 19, "", TITLE[1]), (149, 17, ' class="m"', LANGUAGES)] if narrow else
                [(110, 23, "", " ".join(TITLE)), (140, 19, ' class="m"', LANGUAGES)]))]
    for row, (title, area, count) in enumerate(lanes):
        y = top + row * lane
        block = y + 8 if narrow else y - 9
        parts.append(f'<text x="0" y="{y if narrow else y + 5}" font-size="15">{html.escape(title)}</text>')
        parts.append(f'<path d="M{left} {block + 9}H{width}" stroke="{c["line"]}"/>')
        for i in range(count):
            parts.append(f'<rect class="b {area}" x="{left + i * pitch:.1f}" y="{block}" width="{pitch - gap:.1f}" '
                         f'height="18" rx="2" style="animation-delay:{i * 0.06 + row * 0.2:.2f}s"/>')
        # the count sits on the lane's line, so it covers a piece of it
        x = left + count * pitch + 5
        parts.append(f'<text x="{x:.1f}" y="{block + 14}" font-size="15" font-weight="600" stroke="{BACKGROUND[theme]}" '
                     f'stroke-width="8" paint-order="stroke" stroke-linejoin="round">{count}</text>')
    y = top + len(lanes) * lane + (2 if narrow else 6)
    x = left
    for area, text, space in (("ai", "agentic AI and LLMs", 152), ("data", "data engineering", 134), ("software", "software", 84)):
        parts.append(f'<rect class="{area}" x="{x}" y="{y - 11}" width="11" height="11" rx="2"/>'
                     f'<text x="{x + 17}" y="{y - 1}" font-size="13" class="m">{text}</text>')
        x += space
    if narrow:
        x, y = left, y + 22
    parts.append(f'<text x="{x}" y="{y - 1}" font-size="13" class="m">one block is one merged pull request</text>')
    return svg(width, y + 8, theme, "Ayush Gour. " + summary(lanes), "\n".join(parts))


BACKGROUND = {"light": "#ffffff", "dark": "#0d1117"}


def stack(theme, narrow):
    icons = json.loads((ROOT / "scripts/icons.json").read_text(encoding="utf-8"))
    columns, width = (4, 440) if narrow else (8, 880)
    cell, parts = width / columns, []
    for i, icon in enumerate(icons):
        x, y = (i % columns + 0.5) * cell, (i // columns) * 74
        parts.append(f'<path class="{icon["area"]}" transform="translate({x - 15:.1f} {y + 4}) scale(1.25)" d="{icon["path"]}"/>'
                     f'<text x="{x:.1f}" y="{y + 54}" font-size="13" text-anchor="middle" class="m">{icon["name"]}</text>')
    return svg(width, (len(icons) // columns) * 74 - 8, theme, ", ".join(i["name"] for i in icons), "\n".join(parts))


def summary(lanes):
    return "Merged pull requests: " + ", ".join(f"{title} {count}" for title, _, count in lanes)


def picture(name, alt):
    source = '<source media="{}" srcset="assets/{}.svg">'
    return "\n".join(["<picture>",
                      source.format("(max-width: 600px) and (prefers-color-scheme: dark)", f"{name}-narrow-dark"),
                      source.format("(max-width: 600px)", f"{name}-narrow-light"),
                      source.format("(prefers-color-scheme: dark)", f"{name}-dark"),
                      f'<img src="assets/{name}-light.svg" width="100%" alt="{html.escape(alt)}">',
                      "</picture>"])


def fill(readme, marker, text):
    pattern = re.compile(rf"(<!-- {marker}:start -->).*?(<!-- {marker}:end -->)", re.S)
    if len(pattern.findall(readme)) != 1:
        sys.exit(f"the README needs the marker {marker} once")
    return pattern.sub(lambda m: m[1] + text + m[2], readme)


def main():
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")) if len(sys.argv) > 1 else fetch()
    counts = data["merged"]
    if not counts:
        sys.exit("no merged pull request found, nothing changed")
    repos = sorted(counts, key=lambda r: (-counts[r], r))
    lanes = [(*PROJECTS.get(r, (r.split("/")[1], "other")), counts[r]) for r in repos]
    for theme in THEMES:
        for size, narrow in (("", False), ("-narrow", True)):
            (ROOT / f"assets/log{size}-{theme}.svg").write_text(log(lanes, theme, narrow), encoding="utf-8", newline="\n")
            (ROOT / f"assets/stack{size}-{theme}.svg").write_text(stack(theme, narrow), encoding="utf-8", newline="\n")
    query = urllib.parse.quote_plus(f"is:pr is:merged author:{USER}")
    links = ", ".join(f"[{title}](https://github.com/{r}/pulls?q={query})" for r, (title, _, _) in zip(repos, lanes))
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    readme = fill(readme, "log", "\n" + picture("log", f"Ayush Gour. {' '.join(TITLE)}. {LANGUAGES}. {summary(lanes)}") + "\n")
    names = ", ".join(i["name"] for i in json.loads((ROOT / "scripts/icons.json").read_text(encoding="utf-8")))
    readme = fill(readme, "stack", "\n" + picture("stack", names) + "\n")
    readme = fill(readme, "total", str(sum(counts.values())))
    readme = fill(readme, "projects", str(len(repos)))
    readme = fill(readme, "links", links)
    readme = fill(readme, "issues", str(data["issues"]))
    readme = fill(readme, "resolved", str(data["resolved"]))
    path.write_text(readme, encoding="utf-8", newline="\n")
    print(summary(lanes))


if __name__ == "__main__":
    main()
