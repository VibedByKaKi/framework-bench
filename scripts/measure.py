#!/usr/bin/env python3
"""Run a build command, time it, measure its output, write a JSON result."""
import argparse, glob, gzip, json, os, shutil, subprocess, sys, time

p = argparse.ArgumentParser()
p.add_argument("--framework", required=True)
p.add_argument("--target", required=True)
p.add_argument("--cwd", required=True)
p.add_argument("--size", required=True, help="output file, dir or glob, relative to --cwd")
p.add_argument("--out", required=True)
p.add_argument("--run", type=int, default=1, help="repetition number, one fresh runner per repetition")
p.add_argument("--native", action="store_true")
p.add_argument("--retries", type=int, default=4, help="extra attempts after a failed build, for transient network errors")
p.add_argument("--dist", help="directory to copy the packaged deliverable into")
p.add_argument("cmd", nargs=argparse.REMAINDER)
a = p.parse_args()
cmd = a.cmd[1:] if a.cmd and a.cmd[0] == "--" else a.cmd

attempts = 0
while True:
    attempts += 1
    t0 = time.monotonic()
    rc = subprocess.call(cmd, cwd=a.cwd)
    elapsed = time.monotonic() - t0
    if rc == 0:
        break
    if attempts > a.retries:
        sys.exit(rc)
    print(f"build failed with exit code {rc}, retrying in 30 s (attempt {attempts + 1})", flush=True)
    time.sleep(30)

matches = glob.glob(os.path.join(a.cwd, a.size), recursive=True)
if not matches:
    sys.exit(f"no output matches {a.size}")
path = matches[0]

def files(root):
    if os.path.isfile(root):
        yield root
        return
    for d, _, fs in os.walk(root):
        for f in fs:
            fp = os.path.join(d, f)
            if os.path.isfile(fp) and not os.path.islink(fp):
                yield fp

size = sum(os.path.getsize(f) for f in files(path))
gz = 0
for f in files(path):
    with open(f, "rb") as fh:
        gz += len(gzip.compress(fh.read(), 9))

os.makedirs(a.out, exist_ok=True)
res = {
    "framework": a.framework,
    "target": a.target,
    "native": a.native,
    "run": a.run,
    "build_seconds": round(elapsed, 2),
    "size_bytes": size,
    "size_gzip_bytes": gz,
    "attempts": attempts,
    "output": os.path.relpath(path, a.cwd),
}
with open(os.path.join(a.out, f"{a.framework}-{a.target}-{a.run}.json"), "w") as fh:
    json.dump(res, fh, indent=2)
print(json.dumps(res, indent=2))

if a.dist:
    os.makedirs(a.dist, exist_ok=True)
    name = f"{a.framework}-{a.target}"
    if path.endswith((".apk", ".AppImage")):
        shutil.copy(path, os.path.join(a.dist, name + os.path.splitext(path)[1]))
    else:
        base = path if os.path.isdir(path) else os.path.dirname(path)
        only = None if os.path.isdir(path) else os.path.basename(path)
        if only:
            tmp = os.path.join(a.dist, "_tmp_" + name)
            os.makedirs(tmp)
            shutil.copy(path, tmp)
            shutil.make_archive(os.path.join(a.dist, name), "zip", tmp)
            shutil.rmtree(tmp)
        else:
            shutil.make_archive(os.path.join(a.dist, name), "zip", path)
