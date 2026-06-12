#!/usr/bin/env python3
"""
languagetool_check.py — Grammatik-/Stilprüfung über die öffentliche
LanguageTool-API (kostenlos, max. ~20 Anfragen/Minute, 20 000 Zeichen je Anfrage).

Verwendung:
    python3 languagetool_check.py datei1.md [datei2.txt …]

Gibt gefundene Regeln gebündelt aus; Eigennamen/Markdown-Artefakte
muss man selbst herausfiltern.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from collections import Counter

API = "https://api.languagetool.org/v2/check"


def strip_markdown(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^[#>\-\*\|\s]+", "", text, flags=re.M)
    text = re.sub(r"[*_`#|]", "", text)
    return text.replace(" ", " ")


def check(name, raw):
    text = strip_markdown(raw)[:19000]
    data = urllib.parse.urlencode({"text": text, "language": "de-DE"}).encode()
    with urllib.request.urlopen(urllib.request.Request(API, data=data),
                                timeout=30) as resp:
        matches = json.load(resp)["matches"]

    print(f"\n════ {name}: {len(matches)} Treffer ════")
    rules = Counter()
    example = {}
    for m in matches:
        key = f"{m['rule']['category']['id']}/{m['rule']['id']}"
        rules[key] += 1
        if key not in example:
            ctx = m["context"]["text"]
            off, ln = m["context"]["offset"], m["context"]["length"]
            example[key] = (ctx[off:off + ln], m["message"][:80])
    for key, n in rules.most_common(12):
        flagged, msg = example[key]
        print(f"  {n:>3}× {key}\n       »{flagged}« — {msg}")


def main():
    for i, arg in enumerate(sys.argv[1:]):
        if i:
            time.sleep(3.5)  # Rate-Limit der freien API
        p = Path(arg)
        check(p.name, p.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
