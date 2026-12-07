#!/usr/bin/env python3
"""Read result JSON files, rank them per target, rewrite the README results block."""
import glob, json, os, statistics, sys
from collections import defaultdict

results_dir, readme = sys.argv[1], sys.argv[2]
notes_out = sys.argv[3] if len(sys.argv) > 3 else None
START, END = "<!-- RESULTS:START -->", "<!-- RESULTS:END -->"
TARGETS = [("linux", "Desktop (Linux)"), ("android", "Mobile (Android arm64)"), ("web", "Web")]
LABEL = {"flutter": "Flutter", "flock": "Flock", "perry": "Perry", "dioxus": "Dioxus", "fyne": "Fyne", "flet": "Flet", "slint": "Slint", "avalonia": "Avalonia", "uno": "Uno Platform", "tauri": "Tauri 2", "compose": "Compose Multiplatform"}
NATIVE = {"linux": "GTK 4 (C)", "android": "Kotlin (Android Views)", "web": "HTML + JS"}

REPO = os.environ.get("GITHUB_REPOSITORY", "VibedByKaKi/framework-bench")

def asset(r):
    ext = {"android": "apk", "linux": "AppImage"}.get(r["target"], "zip")
    return f"https://github.com/{REPO}/releases/download/latest/{r['framework']}-{r['target']}.{ext}"

runs = defaultdict(list)
for f in sorted(glob.glob(os.path.join(results_dir, "**", "*.json"), recursive=True)):
    r = json.load(open(f))
    runs[(r["framework"], r["target"])].append(r)

def sd(values):
    return statistics.stdev(values) if len(values) > 1 else 0.0

rows = []
for group in runs.values():
    r = dict(group[0])
    r["n"] = len(group)
    r["attempts"] = max(g.get("attempts", 1) for g in group)
    for key in ("build_seconds", "size_bytes", "size_gzip_bytes"):
        vals = [g[key] for g in group]
        r[key], r[key + "_sd"] = statistics.mean(vals), sd(vals)
    rows.append(r)
rows.sort(key=lambda r: (r["target"], r["framework"]))
by_target = defaultdict(list)
for r in rows:
    r["label"] = NATIVE[r["target"]] + " (native)" if r["native"] else LABEL[r["framework"]]
    by_target[r["target"]].append(r)

NBSP = "\u00a0"
RUNS = max((r["n"] for r in rows), default=1)

PM = f"{NBSP}\u00b1{NBSP}"

def mb(n, spread=0.0):
    value, unit, digits = (n / 1e6, "MB", 2) if n >= 1e6 else (n / 1e3, "KB", 1)
    text = f"{value:.{digits}f}"
    err = f"{spread / (1e6 if unit == 'MB' else 1e3):.{digits}f}"
    if float(err) > 0:
        text += PM + err
    return f"{text}{NBSP}{unit}"

def partial(r):
    return "" if r["n"] == RUNS else f" (n={r['n']})"

def seconds(r):
    return f"{r['build_seconds']:.1f}{PM}{r['build_seconds_sd']:.1f}{NBSP}s"

def rank(items, key):
    order = sorted(items, key=lambda r: r[key])
    return {id(r): i + 1 for i, r in enumerate(order)}


def chart_svg(points, xlabel, ylabel):
    """Log-log scatter plot. Both axes share one range, so a decade is the same length on each."""
    import math
    P = 560
    W, H, L, R, T, B = P + 130, P + 90, 70, 60, 30, 60
    vals = [v for p in points for v in p[1:3]]
    lo = 10 ** math.floor(math.log10(min(vals)))
    hi = 10 ** math.ceil(math.log10(max(vals)))
    f = lambda v: (math.log10(max(v, lo)) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    X = lambda v: L + f(v) * (W - L - R)
    Y = lambda v: H - B - f(v) * (H - B - T)
    g = []
    k = round(math.log10(lo))
    while 10 ** k <= hi:
        for m in (1, 2, 5):
            v = 10 ** k * m
            if v > hi: continue
            g.append(f'<line class="grid" x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{H - B}"/><text x="{X(v):.1f}" y="{H - B + 18}" text-anchor="middle">{v:g}</text>')
            g.append(f'<line class="grid" x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}"/><text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
        k += 1
    g.append(f'<text x="{(L + W - R) / 2}" y="{H - 14}" text-anchor="middle" class="axis">{xlabel} (log scale)</text>')
    g.append(f'<text transform="translate(16 {(T + H - B) / 2}) rotate(-90)" text-anchor="middle" class="axis">{ylabel} (log scale)</text>')
    for label, x, y, native, xe, ye in sorted(points, key=lambda p: p[1]):
        colour = "#cf222e" if native else "#0969da"
        if xe:
            x0, x1 = X(max(x - xe, lo)), X(x + xe)
            g.append(f'<path class="bar {"enative" if native else "efw"}" d="M{x0:.1f} {Y(y):.1f}H{x1:.1f}M{x0:.1f} {Y(y) - 4:.1f}V{Y(y) + 4:.1f}M{x1:.1f} {Y(y) - 4:.1f}V{Y(y) + 4:.1f}"/>')
        if ye:
            y0, y1 = Y(max(y - ye, lo)), Y(y + ye)
            g.append(f'<path class="bar {"enative" if native else "efw"}" d="M{X(x):.1f} {y0:.1f}V{y1:.1f}M{X(x) - 4:.1f} {y0:.1f}H{X(x) + 4:.1f}M{X(x) - 4:.1f} {y1:.1f}H{X(x) + 4:.1f}"/>')
        g.append(f'<circle class="{"native" if native else "fw"}" fill="{colour}" cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5"/>')
        g.append(f'<text x="{X(x + xe) + 8:.1f}" y="{Y(y) + 4:.1f}">{label}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">'
            '<style>text{fill:#24292f}.axis{font-size:13px}.grid{stroke:#d0d7de;stroke-width:1}.fw{fill:#0969da}.native{fill:#cf222e}.bar{fill:none;stroke-width:1.5;opacity:.7}.efw{stroke:#0969da}.enative{stroke:#cf222e}'
            '@media (prefers-color-scheme:dark){text{fill:#e6edf3}.grid{stroke:#30363d}.fw{fill:#58a6ff}.native{fill:#ff7b72}.efw{stroke:#58a6ff}.enative{stroke:#ff7b72}}</style>'
            + "".join(g) + '</svg>')

out = []
scores = defaultdict(lambda: {"points": 0, "targets": 0})
for t, title in TARGETS:
    items = by_target.get(t, [])
    if not items:
        continue
    cross = [r for r in items if not r["native"]]
    nat = next((r for r in items if r["native"]), None)
    rt, rs = rank(items, "build_seconds"), rank(items, "size_bytes")
    out.append(f"### {title}\n")
    out.append("| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |")
    out.append("|---|---|---|---|---|---|---|")
    for r in sorted(items, key=lambda r: r["build_seconds"]):
        vt = f"{r['build_seconds'] / nat['build_seconds']:.1f}x" if nat and nat["build_seconds"] else "n/a"
        vs = f"{r['size_bytes'] / nat['size_bytes']:.1f}x" if nat and nat["size_bytes"] else "n/a"
        if r["native"]: vt = vs = "baseline"
        size = mb(r["size_bytes"], r["size_bytes_sd"])
        if t == "web": size += f" ({mb(r['size_gzip_bytes'], r['size_gzip_bytes_sd'])} gzip)"
        out.append(f"| [{r['label']}]({asset(r)}) | {seconds(r)}{partial(r)}{'' if r.get('attempts', 1) == 1 else ' †'} | {rt[id(r)]} | {size} | {rs[id(r)]} | {vt} | {vs} |")
    out.append("")
    crt, crs = rank(cross, "build_seconds"), rank(cross, "size_bytes")
    for r in cross:
        scores[r["framework"]]["points"] += crt[id(r)] + crs[id(r)]
        scores[r["framework"]]["targets"] += 1
    if cross:
        fast = min(cross, key=lambda r: r["build_seconds"])
        small = min(cross, key=lambda r: r["size_bytes"])
        out.append(f"Fastest cross-platform build: **{fast['label']}**. Smallest cross-platform output: **{small['label']}**.\n")

if scores:
    ntargets = max(s["targets"] for s in scores.values())
    full = {k: v for k, v in scores.items() if v["targets"] == ntargets}
    out.append("### Overall (cross-platform frameworks only)\n")
    out.append("Score is the sum of the build-time rank and the size rank on every target. Lower is better.\n")
    out.append("| Place | Framework | Targets built | Score |")
    out.append("|---|---|---|---|")
    for i, (k, v) in enumerate(sorted(scores.items(), key=lambda kv: (-kv[1]["targets"], kv[1]["points"])), 1):
        out.append(f"| {i} | {LABEL[k]} | {v['targets']}/{len(TARGETS)} | {v['points']} |")
    out.append("")

def pair(fw):
    d = next((r for r in rows if r["framework"] == fw and r["target"] == "linux"), None)
    a = next((r for r in rows if r["framework"] == fw and r["target"] == "android"), None)
    return (d, a) if d and a else None

docs = os.path.join(os.path.dirname(os.path.abspath(readme)), "docs")
pairs = [pr for pr in map(pair, sorted({r["framework"] for r in rows})) if pr]
if pairs:
    os.makedirs(docs, exist_ok=True)
    name = lambda d: "Native baseline" if d["native"] else d["label"]
    time_pts = [(name(d), d["build_seconds"], a["build_seconds"], d["native"], d["build_seconds_sd"], a["build_seconds_sd"]) for d, a in pairs]
    open(os.path.join(docs, "build-time.svg"), "w").write(chart_svg(time_pts, "Desktop (Linux) build time, seconds", "Mobile (Android arm64) build time, seconds"))
    out.append("### Desktop against mobile build time\n")
    out.append("![Scatter plot of desktop build time against Android build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is faster.](docs/build-time.svg)\n")
    quad = lambda *v: sum(x * x for x in v) ** 0.5
    size_pts = [(name(d), (d["size_bytes"] + a["size_bytes"]) / 1e6, d["build_seconds"] + a["build_seconds"], d["native"],
                 quad(d["size_bytes_sd"], a["size_bytes_sd"]) / 1e6, quad(d["build_seconds_sd"], a["build_seconds_sd"])) for d, a in pairs]
    open(os.path.join(docs, "size-time.svg"), "w").write(chart_svg(size_pts, "Desktop + Android output size, MB", "Desktop + Android build time, seconds"))
    out.append("### Output size against build time\n")
    out.append("![Scatter plot of combined desktop and Android output size against combined build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is smaller and faster.](docs/size-time.svg)\n")

out.append(f"Times and sizes are the mean of {RUNS} runs, each on its own fresh runner. The value after the \u00b1 sign is the sample standard deviation, so it shows how far single runs scatter. A size without it was identical in every run. A cell marked (n=2) averages fewer runs because the others failed.\n")
if any(r.get("attempts", 1) > 1 for r in rows):
    out.append("† The build failed on a network error and passed on a retry. The time is for the passing attempt, which may reuse files the failed one downloaded.\n")
body = "\n".join(out) if out else "No results yet."
text = open(readme).read()
a, b = text.index(START), text.index(END)
open(readme, "w").write(text[: a + len(START)] + "\n\n" + body + "\n" + text[b:])
if notes_out:
    open(notes_out, "w").write("Built by CI from the commit this release points to. Android APKs are re-signed with a throwaway debug key so they install. Desktop builds are AppImages, which need chmod +x after download, and web builds are zip files.\n\n" + body + "\n")
