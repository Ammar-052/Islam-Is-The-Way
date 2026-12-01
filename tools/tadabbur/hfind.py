# -*- coding: utf-8 -*-
import io, json, os, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.environ["TEMP"], "iitw-hadith")
book, phrase = sys.argv[1], sys.argv[2]
def bare(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))
    return t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
j = json.load(io.open(os.path.join(D, "ara-%s.json" % book), encoding="utf-8"))
for h in j["hadiths"]:
    if phrase in bare(h["text"]):
        print(h["hadithnumber"], h.get("arabicnumber"), h["text"][:300])
