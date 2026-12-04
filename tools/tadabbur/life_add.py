# -*- coding: utf-8 -*-
"""life_add.py — append cards to a Quran-in-Your-Life section in the same
layout as the hand-written ones. add(name, items, tile=(old, new)...)."""
import io, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = os.path.join(os.environ.get("IITW_ROOT", r"C:\Users\User\islam-is-the-way-site"), "js", "life", "%s.js")


def js(s):
    return json.dumps(s, ensure_ascii=False)


def item_js(it):
    for k in ("v", "say", "sayAr", "live", "liveAr", "ex", "exAr"):
        if k not in it:
            raise SystemExit("card %s lacks %s" % (it.get("v"), k))
    if len(it["ex"]) < 2 or len(it["ex"]) != len(it["exAr"]):
        raise SystemExit("card %s: ex/exAr counts" % it["v"])
    lines = ['    { v: %s,' % js(it["v"])]
    for k in ("say", "sayAr", "live", "liveAr"):
        lines.append('      %s: %s,' % (k, js(it[k])))
    for k in ("ex", "exAr"):
        pad = " " * len('      %s: [' % k)
        lines.append('      %s: [%s],' % (k, (",\n" + pad).join(js(x) for x in it[k])))
    for k in ("note", "noteAr"):
        if k in it:
            lines.append('      %s: %s,' % (k, js(it[k])))
    if it.get("hadith"):
        hs = ['{\n        en: %s,\n        ar: %s,\n        src: %s,\n        srcAr: %s,\n        s: "hadith" }'
              % (js(h["en"]), js(h["ar"]), js(h["src"]), js(h["srcAr"])) for h in it["hadith"]]
        lines.append('      hadith: [' + ", ".join(hs) + '],')
    return "\n".join(lines).rstrip(",") + " }"


def add(name, items, swaps=()):
    p = R % name
    s = io.open(p, encoding="utf-8").read()
    have = set(re.findall(r'\bv:\s*"([^"]+)"', s))
    for it in items:
        if it["v"] in have:
            raise SystemExit("%s already has %s" % (name, it["v"]))
    for a, b in swaps:
        if s.count(a) != 1:
            raise SystemExit("%s: expected once: %s" % (name, a[:60]))
        s = s.replace(a, b)
    idx = s.rfind("\n  ]\n};")
    if idx < 0:
        raise SystemExit("%s: end of items not found" % name)
    s = s[:idx] + ",\n" + ",\n".join(item_js(i) for i in items) + s[idx:]
    io.open(p, "w", encoding="utf-8", newline="").write(s)
    print("%s: +%d cards (now %d)" % (name, len(items), len(have) + len(items)))
