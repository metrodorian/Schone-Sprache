# Schöne Sprache

Werkzeug für schöne, verständliche deutsche Texte. Es kombiniert drei bewährte Standards:

1. **Wolf Schneiders Stilregeln** (*Deutsch für junge Profis*) — die Stil-Hausordnung: Verben statt Substantivierungen, konkret statt abstrakt, Hauptsachen in Hauptsätze, starke Satzanfänge.
2. **Hamburger Verständlichkeitsmodell** (Langer / Schulz von Thun / Tausch) — die Checkliste: Einfachheit, Gliederung, Prägnanz, anregende Zusätze.
3. **Wiener Sachtextformel** — das automatische Maß: Lesbarkeit als Schulstufe (4 = leicht … 15 = sehr schwer).

Bewusst **nicht** verwendet: DIN 8581-1 / Leichte Sprache — die plätten den Erzählton.

## Skripte

| Skript | Zweck |
|---|---|
| `pruefe_text.py` | Lesbarkeit (Wiener Sachtextformel, Flesch, LIX) + Stil-Heuristiken: schwache Das/Es-Satzanfänge, Doppel-Einschub-Sätze, Passiv, Füllwörter, Blähwörter, „man"-Häufung, Superlativ-Kronen, gerade Anführungszeichen. Nur Standardbibliothek. |
| `languagetool_check.py` | Grammatik + Rechtschreibung über die öffentliche LanguageTool-API (kostenlos, gedrosselt). |

```bash
python3 pruefe_text.py kapitel.md
cat text.txt | python3 pruefe_text.py
python3 languagetool_check.py kapitel.md
```

## Claude-Skill

Das Werkzeug ist als persönlicher Claude-Skill eingerichtet (`~/.claude/skills/schoene-sprache/`). In jedem Chat genügt: **„Mach daraus bitte schöne Sprache."** Der Skill misst erst mit `pruefe_text.py`, überarbeitet dann nach den Regeln und prüft zum Schluss, dass Ton und Lesbarkeit erhalten bleiben.
