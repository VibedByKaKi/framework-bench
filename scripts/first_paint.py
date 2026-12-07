#!/usr/bin/env python3
"""Measure the time from launch to the first paint of an app's UI on an Android device or emulator.

Each run records the whole screen while the app cold starts, then compares the frames:
the launch is the first frame that differs from the home screen, and the first paint is the
first frame after which the screen keeps matching the final UI. This works for every toolkit,
including the ones whose window Android does not report a "Displayed" time for.

Usage: first_paint.py --agent-device PATH --serial emulator-5554 --out results.json pkg [pkg ...]
Needs ffmpeg and adb on the PATH and the agent-device CLI. A run counts as a failure when the app crashed
or its final screen is blank.
"""
import argparse, json, statistics, subprocess, sys, tempfile, time, os

FPS = 60
W, H = 36, 64
STATUS_BAR_ROWS = 6
NAV_BAR_ROWS = 5
PIXEL_DELTA = 24
LAUNCH_THRESHOLD = 0.02
SETTLED_THRESHOLD = 0.015
BLANK_RANGE = 40

p = argparse.ArgumentParser()
p.add_argument("--agent-device", required=True)
p.add_argument("--serial", required=True, help="adb serial of the device, used to read crash logs")
p.add_argument("--runs", type=int, default=5)
p.add_argument("--wait", type=float, default=8.0, help="seconds to keep recording after the launch")
p.add_argument("--out")
p.add_argument("packages", nargs="+")
a = p.parse_args()


def device(*args, check=True):
    r = subprocess.run([a.agent_device, *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"agent-device {' '.join(args)} failed:\n{r.stdout}{r.stderr}")
    return r


def adb(*args):
    return subprocess.run(["adb", "-s", a.serial, *args], capture_output=True, text=True).stdout


def crashed(pkg):
    log = adb("logcat", "-d", "-b", "crash", "-b", "main", "-v", "brief")
    return any(pkg in line and ("FATAL EXCEPTION" in line or "Fatal signal" in line or "Process: " in line) for line in log.splitlines()) \
        or f"Process: {pkg}" in log or f"Cmdline: {pkg}" in log


def frames(mp4):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps={FPS},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    size = W * H
    return [raw[i:i + size] for i in range(0, len(raw) - size + 1, size)]


def diff(x, y):
    start, end = STATUS_BAR_ROWS * W, (H - NAV_BAR_ROWS) * W
    changed = sum(1 for i in range(start, end) if abs(x[i] - y[i]) > PIXEL_DELTA)
    return changed / (end - start)


def first_paint_ms(mp4):
    fs = frames(mp4)
    if len(fs) < 2:
        return None, "empty video"
    launch = next((i for i, f in enumerate(fs) if diff(f, fs[0]) > LAUNCH_THRESHOLD), None)
    if launch is None:
        return None, "screen never changed"
    final = fs[-1]
    body = final[STATUS_BAR_ROWS * W:(H - NAV_BAR_ROWS) * W]
    if max(body) - min(body) < BLANK_RANGE:
        return None, "the final screen is blank, so the app crashed or drew nothing"
    settled = len(fs) - 1
    while settled > launch and diff(fs[settled - 1], final) < SETTLED_THRESHOLD:
        settled -= 1
    if diff(fs[launch], final) < SETTLED_THRESHOLD:
        settled = launch
    return (settled - launch) * 1000 / FPS, None


results = {}
tmp = tempfile.mkdtemp()
for pkg in a.packages:
    times, notes = [], []
    for run in range(a.runs):
        device("close", pkg, check=False)
        time.sleep(2)
        adb("logcat", "-c")
        mp4 = os.path.join(tmp, f"{pkg}-{run}.mp4")
        device("record", "start", mp4, "--scope", "device", "--hide-touches", "--quality", "high")
        time.sleep(1)
        device("open", pkg, "--relaunch")
        time.sleep(a.wait)
        device("record", "stop")
        ms, note = first_paint_ms(mp4)
        if crashed(pkg):
            ms, note = None, "the app crashed"
        if ms is None:
            notes.append(note)
        else:
            times.append(ms)
        print(f"{pkg} run {run + 1}: {'n/a (' + note + ')' if ms is None else f'{ms:.0f} ms'}", flush=True)
    results[pkg] = {
        "runs_ms": times,
        "mean_ms": statistics.mean(times) if times else None,
        "sd_ms": statistics.stdev(times) if len(times) > 1 else 0.0,
        "notes": notes,
    }
if a.out:
    json.dump(results, open(a.out, "w"), indent=2)
print(json.dumps(results, indent=2))
