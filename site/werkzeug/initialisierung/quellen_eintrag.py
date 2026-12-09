#!/usr/bin/env python3
"""Quellenverzeichnis eines Bandes ohne Modell-YAML nachziehen.

1. --standard  fügt fehlende NGA-Standardquellen (Pub. 131, Pub. 132, List of Lights) aus
               /mnt/project-files/initialisierung/standardquellen.yml in sources/sources.yml ein. Vorhandene
               Einträge gleicher Kennung bleiben unverändert. Mit --auszug <ordner> nur die Quellen, die der
               Bandauszug tatsächlich zuordnet (Pub. 132 nur bei 132-Quellstellen, Pub. 113 nur bei Feuern im
               Text); --nur 131,132,113 legt die Auswahl von Hand fest.
2. --neu <liste.yml>  trägt kurze Einträge über das Programm ein (scripts/sources.py add), damit Kennung,
               Schema und Dubletten das Programm prüft. Format der Liste (vom Modell kurz geschrieben):
                 - title: ACI marina Žut
                   url: https://aci-marinas.com/marina/aci-zut/
                   accessed: 2026-12-07          # oder heute
                   type: webpage                 # book, report, legislation …; Vorgabe webpage
                   kind: web                     # web, book, decree, norm …; Vorgabe web
                   author: Adriatic Croatia International Club
                   short: aci-zut                # optional, ergibt die Kennung
3. --aufraeumen [--entfernen]  listet Quellen, die nirgends im Band vorkommen (nicht in belege.yml, nicht im
               Manuskript oder Recherche-Block, nicht unter research/, editorial/, matter/, story/). Mit --entfernen
               werden sie aus sources/sources.yml gelöscht (Stolperstein Apulien: 33 Altquellen aus dem Quellband).
               Vorher belege.py laufen lassen; als benutzt gilt auch die Nennung von Nummer (28/2026) oder Host der URL.
Aufruf: python3 quellen_eintrag.py <band> [--standard [--auszug <ordner> | --nur 131,132,113]] [--neu liste.yml]
"""
import argparse, os, re, subprocess, sys
import yaml

STD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "standardquellen.yml")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band"); ap.add_argument("--standard", action="store_true")
    ap.add_argument("--nur"); ap.add_argument("--auszug"); ap.add_argument("--neu")
    ap.add_argument("--aufraeumen", action="store_true"); ap.add_argument("--entfernen", action="store_true")
    a = ap.parse_args()
    sf = os.path.join(a.band, "sources/sources.yml")
    if a.standard:
        doc = (yaml.safe_load(open(sf, encoding="utf-8")) if os.path.exists(sf) else None) or {"references": []}
        have = {r["id"] for r in doc.get("references") or []}
        std = yaml.safe_load(open(STD, encoding="utf-8"))["references"]
        nur = a.nur.split(",") if a.nur else ["131", "132", "113"]
        if a.auszug and not a.nur:
            idx = open(os.path.join(a.auszug, "index.md"), encoding="utf-8").read()
            fe = yaml.safe_load(open(os.path.join(a.auszug, "feuer.yml"), encoding="utf-8")) or {}
            nur = [n for n in ("131", "132") if f"{n}:" in idx]
            if any(l.get("im_text") for l in fe.get("feuer") or []):
                nur.append("113")
        want = [r for r in std if any(f"pub{n}" in r["id"] for n in nur)]
        add = [r for r in want if r["id"] not in have]
        if add:
            raw = open(sf, encoding="utf-8").read() if os.path.exists(sf) else ""
            if raw.strip() and list(doc) == ["references"] and raw.lstrip().startswith("references:"):
                # nur anhängen: vorhandene Formatierung bleibt unverändert
                block = yaml.safe_dump(add, allow_unicode=True, sort_keys=False, width=120)
                open(sf, "a", encoding="utf-8").write(("" if raw.endswith("\n") else "\n") + block)
            else:
                doc.setdefault("references", []).extend(add)
                os.makedirs(os.path.dirname(sf), exist_ok=True)
                yaml.safe_dump(doc, open(sf, "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=120)
        print(f"Standardquellen: {len(add)} ergänzt ({', '.join(r['id'] for r in add) or '–'}), {len(want) - len(add)} schon vorhanden")
    if a.aufraeumen:
        raw = open(sf, encoding="utf-8").read()
        refs = (yaml.safe_load(raw) or {}).get("references") or []
        ids = [r["id"] for r in refs]
        text = []
        for wurzel in ("chapters", "matter", "research", "editorial", "story", "sources/belege.yml", "ghostwriter.yml"):
            pf = os.path.join(a.band, wurzel)
            files = [pf] if os.path.isfile(pf) else [os.path.join(d, f) for d, _, fs in os.walk(pf) for f in fs
                                                      if f.endswith((".md", ".yml", ".yaml"))]
            for f in files:
                text.append(open(f, encoding="utf-8", errors="ignore").read())
        alles = "\n".join(text)
        def spuren(r):
            """Kennung, Nummern im Titel (28/2026, Pub. 131) und Host der URL: Quellen werden oft im Klartext genannt."""
            ti = r.get("title") or ""
            s = [r["id"]] + re.findall(r"\b\d+/\d{2,4}\b", ti)
            m = re.search(r"\bn\.\s?(\d+)\b.*?(\d{4})", ti)
            if m:
                s.append(f"{m[1]}/{m[2]}")                      # „n.140 del 20.05.2026“ → 140/2026
            dp = ((r.get("issued") or {}).get("date-parts") or [[]])[0]
            if len(dp) == 3:
                s.append(f"{dp[2]:02d}.{dp[1]:02d}.{dp[0]}")    # Ausgabedatum, z. B. DM 09.12.2009
            host = re.sub(r"^https?://(www\.)?", "", r.get("URL") or "").split("/")[0]
            return s + ([host] if host else [])
        tot = [r["id"] for r in refs if not r["id"].startswith("src-nga-pub1")
               and not any(x in alles for x in spuren(r))]
        if a.entfernen and tot:
            teile = re.split(r"(?m)^(?=- id: )", raw)
            raw = "".join(x for x in teile if not any(x.startswith(f"- id: {i}\n") for i in tot))
            open(sf, "w", encoding="utf-8").write(raw)
        print(f"Quellen: {len(ids)} im Verzeichnis, {len(tot)} ohne erkennbaren Bezug (Vorschlag, vor dem Löschen ansehen)"
              + (" entfernt" if a.entfernen and tot else (" (mit --entfernen löschen): " + ", ".join(tot[:12]) + (" …" if len(tot) > 12 else "") if tot else "")))
    if a.neu:
        prog = os.path.join(a.band, "scripts/sources.py")
        for e in yaml.safe_load(open(a.neu, encoding="utf-8")) or []:
            cmd = [sys.executable, prog, a.band, "add", "--type", e.get("type", "webpage"), "--title", e["title"],
                   "--kind", e.get("kind", "web")]
            for k, opt in (("url", "--url"), ("accessed", "--accessed"), ("short", "--short"), ("year", "--year"),
                           ("publisher", "--publisher"), ("authority", "--authority"), ("license", "--license"), ("id", "--id")):
                if e.get(k):
                    cmd += [opt, str(e[k])]
            for au in ([e["author"]] if isinstance(e.get("author"), str) else e.get("author") or []):
                cmd += ["--author", au]
            r = subprocess.run(cmd, capture_output=True, text=True)
            print((r.stdout or r.stderr).strip().splitlines()[-1] if (r.stdout or r.stderr).strip() else f"{e['title']}: Exit {r.returncode}")


if __name__ == "__main__":
    main()
