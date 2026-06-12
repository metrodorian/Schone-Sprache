#!/usr/bin/env python3
"""
pruefe_text.py — Diagnose für schöne, verständliche deutsche Texte.

Misst Lesbarkeit (Wiener Sachtextformel, Flesch-Amstad, LIX) und prüft
Schneider-Stilregeln + Hamburger Verständlichkeitsmodell heuristisch:
schwache Satzanfänge, Schachtelsätze mit Doppel-Einschüben, Passiv,
Füllwörter, Blähwörter, unpersönliches „man", gerade Anführungszeichen.

Verwendung:
    python3 pruefe_text.py datei1.md [datei2.txt …]
    cat text.txt | python3 pruefe_text.py

Nur Standardbibliothek — läuft überall.
"""
import re
import sys
from pathlib import Path

FUELLWOERTER = ["eigentlich", "irgendwie", "quasi", "sozusagen", "ziemlich",
                "relativ", "wirklich", "tatsächlich", "halt", "eben",
                "einfach", "wohl", "durchaus", "letztlich", "gewissermaßen"]

BLAEHWOERTER = [r"erfolg(t|en)\b", r"durchführ", r"beinhalte", r"gewährleist",
                r"sich befind", r"stattfind", r"in der Lage", r"im Rahmen",
                r"im Bereich", r"zur Verfügung", r"grundsätzlich",
                r"letztendlich", r"diesbezüglich", r"seitens", r"mittels"]


def strip_markdown(text):
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^[#>\-\*\|\s]+", "", text, flags=re.M)
    text = re.sub(r"[*_`#|]", "", text)
    return text.replace(" ", " ")


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip() for p in parts
            if len(re.findall(r"[A-Za-zÄÖÜäöüß]{2,}", p)) >= 3]


def syllables(word):
    return max(1, len(re.findall(r"[aeiouyäöü]+", word.lower())))


def analyze(name, raw):
    text = strip_markdown(raw)
    sents = sentences(text)
    words = [w for s in sents for w in re.findall(r"[A-Za-zÄÖÜäöüß]+", s)]
    if not words or not sents:
        print(f"{name}: zu wenig Text.")
        return

    syl = [syllables(w) for w in words]
    n_w, n_s = len(words), len(sents)
    asl = n_w / n_s
    asw = sum(syl) / n_w
    ms = 100 * sum(1 for x in syl if x >= 3) / n_w
    iw = 100 * sum(1 for w in words if len(w) > 6) / n_w
    es = 100 * sum(1 for x in syl if x == 1) / n_w
    wstf = 0.1935 * ms + 0.1672 * asl + 0.1297 * iw - 0.0327 * es - 0.875
    flesch = 180 - asl - 58.5 * asw
    lix = asl + iw

    print(f"\n════ {name} ════")
    print(f"Wörter: {n_w} · Sätze: {n_s} · Ø Satzlänge: {asl:.1f} Wörter")
    print(f"Wiener Sachtextformel: {wstf:.1f} (Schulstufe; Ziel ~7–9)")
    print(f"Flesch (deutsch): {flesch:.0f} (60–70 = gut lesbar) · LIX: {lix:.0f}")

    # — Schneider/Hamburg-Heuristiken —
    findings = []

    das_es = [s for s in sents if re.match(r"(Das|Es|Dies) ", s)]
    if len(das_es) > n_s * 0.08:
        findings.append((f"{len(das_es)}× Satzanfang mit „Das/Es/Dies“ "
                         f"({100*len(das_es)/n_s:.0f} % — Subjekt nach vorn ziehen)",
                         [s[:90] for s in das_es[:3]]))

    monster = [s for s in sents if len(s.split()) > 25
               and (s.count("—") >= 2 or (s.count("—") >= 1 and "(" in s))]
    if monster:
        findings.append((f"{len(monster)} Satz/Sätze >25 Wörter mit Doppel-Einschub "
                         "(am Gedankenstrich teilen)", [s[:90] for s in monster[:3]]))

    passiv = [s for s in sents
              if re.search(r"\b(wird|werden|wurde|wurden|worden)\b", s)
              and re.search(r"\bge\w+(t|en)\b", s)]
    if len(passiv) > n_s * 0.1:
        findings.append((f"{len(passiv)}× Passiv-Verdacht (aktiv formulieren)",
                         [s[:90] for s in passiv[:2]]))

    man = re.findall(r"[^.!?]*\bman\b[^.!?]*", text)
    if len(man) > n_s * 0.06:
        findings.append((f"{len(man)}× „man“ (wo natürlich: direkt ansprechen)",
                         [m.strip()[:90] for m in man[:2]]))

    fuell = {}
    low = " " + text.lower() + " "
    for f in FUELLWOERTER:
        c = len(re.findall(r"(?<![a-zäöüß])" + f + r"(?![a-zäöüß])", low))
        if c:
            fuell[f] = c
    if sum(fuell.values()) > n_w / 100:
        top = ", ".join(f"{k} ({v}×)" for k, v in
                        sorted(fuell.items(), key=lambda x: -x[1])[:5])
        findings.append((f"Füllwörter gehäuft: {top}", []))

    blaeh = []
    for b in BLAEHWOERTER:
        for m in re.finditer(b, text, re.I):
            blaeh.append(text[max(0, m.start()-30):m.end()+30].replace("\n", " "))
    if blaeh:
        findings.append((f"{len(blaeh)}× Blähwort/Amtsdeutsch", blaeh[:3]))

    sup = re.findall(r"[^.!?]*(?:beste[nrs]?\b[^.!?]*?(?:der Welt|überhaupt)|"
                     r"mächtigste|wichtigste[^.!?]*überhaupt)[^.!?]*", text)
    if len(sup) > 1:
        findings.append((f"{len(sup)}× Superlativ-Krone (entwerten sich gegenseitig — "
                         "begrenzen oder auf Belegstärke umstellen)",
                         [s.strip()[:90] for s in sup[:3]]))

    quotes = raw.count('"') - len(re.findall(r'<[^>]*"[^>]*>', raw)) * 2
    if quotes > 0:
        findings.append((f"~{quotes}× gerades Anführungszeichen (\") — "
                         "typografisch wäre „…“", []))

    if findings:
        print("\nAuffälligkeiten:")
        for msg, examples in findings:
            print(f"  ⚠ {msg}")
            for ex in examples:
                print(f"      › {ex}…")
    else:
        print("\n✓ Keine Auffälligkeiten — der Text ist in guter Form.")


def main():
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            p = Path(arg)
            analyze(p.name, p.read_text(encoding="utf-8"))
    else:
        analyze("stdin", sys.stdin.read())


if __name__ == "__main__":
    main()
