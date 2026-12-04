# -*- coding: utf-8 -*-
"""lifeused.py s:a [s:a ...] — which life section already uses each verse
(any card whose v range covers it), so new cards pick verses not yet used."""
import glob, io, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.join(os.environ.get("IITW_ROOT", r"C:\Users\User\islam-is-the-way-site"), "js", "life")
used = {}
for p in glob.glob(os.path.join(ROOT, "*.js")):
    name = os.path.basename(p)[:-3]
    if name.startswith("_"):
        continue
    for m in re.finditer(r'\bv:\s*"(\d+):(\d+)(?:-(\d+))?"', io.open(p, encoding="utf-8").read()):
        s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
        for x in range(a, b + 1):
            used.setdefault((s, x), []).append(name)
for arg in sys.argv[1:]:
    s, a = arg.split(":")
    if "-" in a:
        a, b = a.split("-")
    else:
        b = a
    hits = sorted({n for x in range(int(a), int(b) + 1) for n in used.get((int(s), x), [])})
    print("%-9s %s" % (arg, ", ".join(hits) if hits else "-- free"))
