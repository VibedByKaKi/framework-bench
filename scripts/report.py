#!/usr/bin/env python3
"""Read result JSON files, rank them per target, rewrite the README results block."""
import glob, json, os, sys
from collections import defaultdict

results_dir, readme = sys.argv[1], sys.argv[2]
notes_out = sys.argv[3] if len(sys.argv) > 3 else None
START, END = "<!-- RESULTS:START -->", "<!-- RESULTS:END -->"
TARGETS = [("linux", "Desktop (Linux)"), ("android", "Mobile (Android arm64)"), ("web", "Web")]
LABEL = {"flutter": "Flutter", "flock": "Flock", "perry": "Perry", "dioxus": "Dioxus", "fyne": "Fyne", "flet": "Flet", "slint": "Slint", "avalonia": "Avalonia", "tauri": "Tauri 2", "compose": "Compose Multiplatform"}
NATIVE = {"linux": "GTK 4 (C)", "android": "Kotlin (Android Views)", "web": "HTML + JS"}

REPO = os.environ.get("GITHUB_REPOSITORY", "VibedByKaKi/framework-bench")

def asset(r):
    ext = "apk" if r["target"] == "android" else "zip"
    return f"https://github.com/{REPO}/releases/download/latest/{r['framework']}-{r['target']}.{ext}"

rows = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(results_dir, "**", "*.json"), recursive=True))]
by_target = defaultdict(list)
for r in rows:
    r["label"] = NATIVE[r["target"]] + " (native)" if r["native"] else LABEL[r["framework"]]
    by_target[r["target"]].append(r)

NBSP = "\u00a0"

def mb(n): return f"{n / 1e6:.2f}{NBSP}MB" if n >= 1e6 else f"{n / 1e3:.1f}{NBSP}KB"

def rank(items, key):
    order = sorted(items, key=lambda r: r[key])
    return {id(r): i + 1 for i, r in enumerate(order)}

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
        size = mb(r["size_bytes"])
        if t == "web": size += f" ({mb(r['size_gzip_bytes'])}{NBSP}gzip)"
        out.append(f"| [{r['label']}]({asset(r)}) | {r['build_seconds']:.1f}{NBSP}s{'' if r.get('attempts', 1) == 1 else ' †'} | {rt[id(r)]} | {size} | {rs[id(r)]} | {vt} | {vs} |")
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

if any(r.get("attempts", 1) > 1 for r in rows):
    out.append("† The build failed on a network error and passed on a retry. The time is for the passing attempt, which may reuse files the failed one downloaded.\n")
body = "\n".join(out) if out else "No results yet."
text = open(readme).read()
a, b = text.index(START), text.index(END)
open(readme, "w").write(text[: a + len(START)] + "\n\n" + body + "\n" + text[b:])
if notes_out:
    open(notes_out, "w").write("Built by CI from the commit this release points to. Android APKs are re-signed with a throwaway debug key so they install. Desktop and web builds are zip files.\n\n" + body + "\n")
