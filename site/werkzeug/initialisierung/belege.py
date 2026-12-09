#!/usr/bin/env python3
"""Belege (sources/belege.yml) aus den Recherche-Notizen der Abschnitte erzeugen, ohne YAML von Hand (Stolperstein Apulien).

Liest je Abschnitt den Recherche-Block (Notiz „Initialisierung <Datum>“ und Nachträge) und erkennt:
  Pub. 131 (2025) Abschn. 17.9, S. 426; 17.8, S. 422   → Beleg Seehandbuch mit Abschnitten und Seiten
  Pub. 132 … ebenso;  Pub. 113 (Nov. 2025) Nr. 10856, 10860   → Beleg List of Lights mit Feuernummern
  (src-…) oder `src-…`                                   → Beleg für diese Quelle
Vorhandene Belege gleicher Quelle und gleichen Abschnitts bleiben; neu eingetragen wird über
`scripts/sources.py beleg-add` (Kennung, Schema und Dubletten prüft das Programm).

  python3 belege.py <band> [--nur 1.6,2.1] [--probe]     --probe: nur zählen, nichts schreiben
"""
import argparse, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gemeinsam as G
import yaml

PUB = re.compile(r"Pub\.\s*(131|132)\s*\((\d{4})\)\s*((?:Abschn\.\s*)?\d+\.\d+.{0,300})")
ENDE = re.compile(r"\.\s+(?=[A-ZÄÖÜ][a-zäöü])|\s\(|;\s*(?=[A-Za-zÄÖÜ]{3,})|:\s")
LOL = re.compile(r"Pub\.\s*113.{0,25}?Nr\.\s*([\d.,\s]+(?:\([^)]*\)[\d.,\s]*)*)")
SRC = re.compile(r"[(`](src-[a-z0-9-]+)[)`]")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band"); ap.add_argument("--nur"); ap.add_argument("--probe", action="store_true")
    a = ap.parse_args()
    band = G.load_band(a.band)
    if a.nur:
        band = [s for s in band if s["number"] in a.nur.split(",")]
    refs = {r["id"] for r in (yaml.safe_load(open(os.path.join(a.band, "sources/sources.yml"), encoding="utf-8")) or {})
            .get("references") or []}
    bf = os.path.join(a.band, "sources/belege.yml")
    vorhanden = {(b["src"], sec) for b in ((yaml.safe_load(open(bf, encoding="utf-8")) or {}).get("belege") or []
                                         if os.path.exists(bf) else []) for sec in b.get("sections") or []}
    id131 = {"131": G.SRC_ID.get("pub131", "src-nga-pub131-2025"), "132": G.SRC_ID.get("pub132", "src-nga-pub132-2020-stand2024")}
    neu, fehlt = [], set()
    for s in band:
        notiz = re.sub(r"\s*\(PDF[^)]*\)", "", s.get("research") or "")
        titel = s["title"]
        for m in PUB.finditer(notiz):
            src = id131[m[1]]
            loc = re.sub(r"\s+", " ", ENDE.split(m[3])[0]).strip(" ,.")
            loc = loc if loc.startswith("Abschn") else "Abschn. " + loc
            neu.append((src, f"{titel}: Küstenbeschreibung, Landmarken, Gefahren und Regeln des Abschnitts", loc, "likely", s["id"]))
        for m in LOL.finditer(notiz):
            nrs = re.findall(r"\d{4,6}(?:\.\d)?", m[1])
            if nrs:
                neu.append((G.LOL_ID, f"{titel}: Kennungen, Feuerhöhen und Tragweiten der genannten Feuer (Stand 2025)",
                            "Nr. " + ", ".join(nrs), "confirmed", s["id"]))
        for m in SRC.finditer(notiz):
            if m[1] in refs and m[1] not in id131.values() and m[1] != G.LOL_ID:
                neu.append((m[1], f"{titel}: Angaben nach dieser Quelle (siehe Recherche-Notiz)", None, "likely", s["id"]))
            elif m[1] not in refs:
                fehlt.add(m[1])
    gesehen, eintragen = set(), []
    for e in neu:
        if (e[0], e[4]) in vorhanden or (e[0], e[4]) in gesehen or e[0] not in refs:
            continue
        gesehen.add((e[0], e[4])); eintragen.append(e)
    if not a.probe:
        prog = os.path.join(a.band, "scripts/sources.py")
        for src, claim, loc, cert, sec in eintragen:
            cmd = [sys.executable, prog, a.band, "beleg-add", "--src", src, "--claim", claim, "--certainty", cert, "--section", sec]
            if loc:
                cmd += ["--locator", loc]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode:
                print(f"Fehler bei {sec}/{src}: {(r.stderr or r.stdout).strip().splitlines()[-1]}")
    print(f"Belege: {len(eintragen)} {'würden ' if a.probe else ''}neu eingetragen, {len(neu) - len(eintragen)} schon vorhanden/doppelt"
          + (f"; unbekannte Kennungen: {', '.join(sorted(fehlt))}" if fehlt else ""))


if __name__ == "__main__":
    main()
