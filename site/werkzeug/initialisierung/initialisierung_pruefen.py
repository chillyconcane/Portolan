#!/usr/bin/env python3
"""Alle mechanischen Prüfungen einer Band-Initialisierung in einem Aufruf, ein kurzer Bericht (ohne KI, ohne Netz).

Ein Thread liest danach nur diesen Bericht statt Manuskript, Ortsregister und Prüfprotokolle selbst durchzugehen.
Geprüft:
  - Projektstruktur (scripts/validate_project.py), Quellen (scripts/sources.py check), Positionen (scripts/positions.py),
    Ortsverweise (scripts/place_refs.py)
  - KI-typische Muster je Abschnitt (templates/qa/ki-muster.yml + style.avoid, wie die Analyse „Sprache“)
  - Reste im Manuskript: Quellenmarker [@…], „QUELLE PRÜFEN“, TODO, Platzhalter, Bearbeitungsvermerke
  - Querverweise „x.y“ auf vorhandene Abschnittsnummern
  - Ortsregister: Orte ohne Position, ohne Abschnitt, Abschnitte ohne Ort; ###-Überschriften ohne Ortszuordnung
  - Pflichtsatz zu Positionsangaben im Vorwort, Vermerk „Redaktionsstand“
  - Abschnittsstatus und Schreibfreigaben (approvals.yml)
  - Band- und Serienbeschreibung (beschreibung.py): Platzhalter, interne Begriffe, Mindestlänge; Hinweis,
    mit --pflicht-beschreibung (Stufe abschluss, initialisierter Band) Fehler
  - Ausführlichkeit je Abschnitt (ausfuehrlichkeit.py): auffällig knappe Abschnitte und Orte, Aufzählungen,
    mit --auszug Vergleich mit den Quellstellen des Bandauszugs; immer nur Hinweis
Aufruf: python3 initialisierung_pruefen.py <band-checkout> [--out bericht.md] [--json]
        [--branch buch/…] [--serien <ordner series>] [--pflicht-beschreibung] [--auszug <bandauszug>]
Exit 0 = keine Fehler (Hinweise möglich), 1 = Fehler.
"""
import argparse, collections, glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gemeinsam as G
import beschreibung as BE
import ausfuehrlichkeit as AU
import yaml

POS_SATZ = "Positionsangaben dienen der räumlichen Zuordnung"
RESTE = [(r"\[@[\w-]+", "Quellenmarker [@…]"), (r"QUELLE PRÜFEN|QUELLE PRUEFEN", "QUELLE PRÜFEN"),
         (r"\bTODO\b|\bFIXME\b", "TODO"), (r"\[PLATZHALTER[^\]]*\]", "Platzhalter"),
         (r"\b(?:laut Vorlage|die Vorlage beschreibt|laut Handbuch|die Quellen sagen)\b", "Quellenreferat"),
         (r"für diesen Band nicht belegt", "Formel „für diesen Band nicht belegt“")]


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().splitlines()
    return r.returncode, out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band"); ap.add_argument("--out"); ap.add_argument("--json", action="store_true")
    ap.add_argument("--branch", help="Buchbranch, um die Serie in --serien zu finden")
    ap.add_argument("--serien", help="Ordner series/ des Standard-Branchs (Serienbeschreibung)")
    ap.add_argument("--pflicht-beschreibung", action="store_true",
                    help="Befunde der Beschreibungen als Fehler statt Hinweis (nach der Initialisierung)")
    ap.add_argument("--auszug", help="Bandauszug (Ordner mit abschnitte/*.md) für die Ausführlichkeit")
    a = ap.parse_args()
    b = os.path.abspath(a.band)
    fehler, hinweise, zeilen = [], [], []

    # 1. Programmprüfungen
    for name, cmd in (("Projektstruktur", ["scripts/validate_project.py", "."]), ("Quellen", ["scripts/sources.py", ".", "check"]),
                      ("Positionen", ["scripts/positions.py", "."]), ("Ortsverweise", ["scripts/place_refs.py", "."])):
        if not os.path.exists(os.path.join(b, cmd[0])):
            hinweise.append(f"{name}: {cmd[0]} fehlt im Band"); continue
        rc, out = run([sys.executable] + cmd, b)
        last = out[-1] if out else ""
        zeilen.append(f"| {name} | {'bestanden' if rc == 0 else 'FEHLER'} | {last[:140]} |")
        if rc != 0:
            fehler.append(f"{name}: " + "; ".join(out[-5:])[:600])

    band = G.load_band(b)
    nums = {s["number"] for s in band}
    cfg = yaml.safe_load(open(os.path.join(b, "ghostwriter.yml"), encoding="utf-8")) or {}

    # 2. KI-Muster (Programmfunktion der Analyse „Sprache“)
    ki = collections.Counter(); ki_stellen = []
    try:
        sys.path.insert(0, os.path.join(b, "scripts"))
        import analyze
        pats = analyze.ai_patterns(cfg)
        for s in band:
            for f in analyze.check_ai_patterns(s["body"], pats) or []:
                lab = f.get("label") if isinstance(f, dict) else str(f)
                ki[lab] += 1; ki_stellen.append(f"{s['number']}: {lab}")
        zeilen.append(f"| KI-typische Muster | {sum(ki.values())} Treffer | {', '.join(f'{k} {v}' for k, v in ki.most_common(4)) or '–'} |")
        if ki:
            hinweise += [f"KI-Muster {x}" for x in ki_stellen[:30]]
    except Exception as e:  # Programmstand ohne diese Funktion
        hinweise.append(f"KI-Muster nicht geprüft: {e}")

    # 3. Reste und Querverweise
    rest = collections.Counter(); xref_bad = []
    for s in band:
        for rx, lab in RESTE:
            n = len(re.findall(rx, s["body"]))
            if n:
                rest[lab] += n; hinweise.append(f"{s['number']}: {lab} ({n}×)")
        for m in re.finditer(r"(?:Abschnitt|Abschn\.|siehe|vgl\.|→)\s*(\d{1,2}\.\d{1,2})\b", re.sub(r"\[@[^\]]*\]", "", s["body"])):
            if m[1] not in nums:
                xref_bad.append(f"{s['number']} → {m[1]}")
    zeilen.append(f"| Reste im Manuskript | {sum(rest.values())} | {', '.join(f'{k} {v}' for k, v in rest.items()) or '–'} |")
    zeilen.append(f"| Querverweise auf fehlende Abschnitte | {len(xref_bad)} | {', '.join(xref_bad[:8]) or '–'} |")
    if rest.get("Quellenmarker [@…]"):
        fehler.append(f"Sichtbare Quellenmarker im Manuskript: {rest['Quellenmarker [@…]']}")
    if xref_bad:
        fehler.append("Querverweise ohne Ziel: " + ", ".join(xref_bad))

    # 4. Ortsregister und Überschriften
    places = G.load_places(b)
    ohne_pos = [p["id"] for p in places if not p.get("position")]
    ohne_sec = [p["id"] for p in places if not p.get("sections")]
    sec_mit_ort = {x for p in places for x in p.get("sections") or []}
    ohne_ort = [s["number"] for s in band if s["id"] not in sec_mit_ort]
    zuf = os.path.join(b, "research/ortsunterabschnitte.yml")
    zugeordnet = set()
    if os.path.exists(zuf):
        for z in (yaml.safe_load(open(zuf, encoding="utf-8")) or {}).get("zuordnungen", []) or []:
            zugeordnet.add((z.get("abschnitt"), G.norm(re.sub(r"^\d+(\.\d+)*\s+", "", z.get("ueberschrift") or ""))))
    h3_frei = [f"{s['number']} {h['text']}" for s in band for h in s["headings"]
               if h["level"] == 3 and (s["id"], G.norm(re.sub(r"^\d+(\.\d+)*\s+", "", h["text"]))) not in zugeordnet]
    zeilen.append(f"| Ortsregister | {len(places)} Orte | {len(places) - len(ohne_pos)} mit Position, {len(ohne_pos)} ohne; "
                  f"{len(ohne_sec)} ohne Abschnitt; {len(ohne_ort)} Abschnitte ohne Ort |")
    zeilen.append(f"| `###`-Überschriften ohne Ortszuordnung | {len(h3_frei)} | {'; '.join(h3_frei[:6]) or '–'} |")
    if ohne_sec:
        hinweise.append("Orte ohne Abschnitt: " + ", ".join(ohne_sec[:20]))

    # 5. Vorwort und Redaktionsstand
    vor = " ".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(b, "matter/**/*.md"), recursive=True))
    vor += " ".join(s["body"] for s in band[:2])
    pos_ok = POS_SATZ in vor
    red = re.search(r"Redaktionsstand:\s*([A-ZÄÖÜa-zäöü]+ \d{4})", vor)
    zeilen.append(f"| Positionshinweis im Vorwort | {'vorhanden' if pos_ok else 'fehlt'} | |")
    zeilen.append(f"| Redaktionsstand | {red[1] if red else 'fehlt'} | |")
    if not pos_ok:
        fehler.append("Pflichtsatz zu Positionsangaben fehlt im Vorwort (Redaktionsregeln)")
    if not red:
        hinweise.append("Vermerk „Redaktionsstand: Monat Jahr“ nicht gefunden")

    # 6. Status und Freigaben
    st = collections.Counter(str(s["status"]) for s in band)
    zeilen.append(f"| Abschnittsstatus | {len(band)} Abschnitte | {', '.join(f'{k} {v}' for k, v in st.items())} |")

    # 7. Band- und Serienbeschreibung
    bes = BE.zeilen(BE.pruefe_band(b, a.branch, a.serien))
    zeilen.append(f"| Beschreibung ({'Pflicht' if a.pflicht_beschreibung else 'vor Initialisierung'}) | "
                  f"{len(bes)} Befunde | {'; '.join(bes)[:300] or '–'} |")
    if bes:
        (fehler if a.pflicht_beschreibung else hinweise).extend(f"Beschreibung {x}" for x in bes)
    if a.serien and not BE.serie_zu_branch(a.serien, a.branch)[0]:
        hinweise.append("Beschreibung: Serie zum Band nicht gefunden, Serienbeschreibung nicht geprüft")

    # 8. Ausführlichkeit je Abschnitt (nur Hinweis, Entscheidung im Strukturlektorat)
    au_secs = AU.lade_band(b)
    au = AU.pruefe(au_secs, auszug=AU.auszug_woerter(a.auszug) if a.auszug else None)
    zeilen.append(f"| Ausführlichkeit (Vorprüfung) | {len(au)} von {len(au_secs)} Abschnitten | "
                  f"Bandmedian {round(AU.median(x['woerter'] for x in au_secs))} Wörter"
                  f"{'' if a.auszug else ', ohne Auszugsvergleich'}; {', '.join(x['nummer'] for x, _ in au[:12]) or '–'} |")
    hinweise += [f"Ausführlichkeit {z}" for z in AU.zeilen(au)]

    words = sum(len(s["body"].split()) for s in band)
    kopf = [f"# Prüfbericht Initialisierung: {G.band_name(b)}", "",
            f"Band-Checkout `{b}` · Commit `{run(['git', 'rev-parse', '--short', 'HEAD'], b)[1][0] if os.path.isdir(os.path.join(b, '.git')) or os.path.exists(os.path.join(b, '.git')) else '?'}` · "
            f"{len(band)} Abschnitte, rund " + f"{words:,}".replace(",", ".") + " Wörter. Erzeugt mit initialisierung_pruefen.py (ohne KI).", "",
            f"**Ergebnis:** {len(fehler)} Fehler, {len(hinweise)} Hinweise. Ein grüner Lauf bestätigt keine fachliche Richtigkeit.", "",
            "| Prüfung | Ergebnis | Einzelheiten |", "|---|---|---|"]
    L = kopf + zeilen + [""]
    if fehler:
        L += ["## Fehler", ""] + [f"- {x}" for x in fehler] + [""]
    if hinweise:
        L += ["## Hinweise", ""] + [f"- {x}" for x in hinweise[:60]] + ([f"- … {len(hinweise) - 60} weitere"] if len(hinweise) > 60 else []) + [""]
    if ohne_pos:
        L += ["## Orte ohne Position", "", ", ".join(ohne_pos), ""]
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt + "\n")
    if a.json:
        print(json.dumps(dict(fehler=fehler, hinweise=hinweise, ohne_position=ohne_pos), ensure_ascii=False, indent=1))
    else:
        print(txt)
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
