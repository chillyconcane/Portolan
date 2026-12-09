#!/usr/bin/env python3
"""Bandauswahl für den Workflow „Initialisierung: mechanische Schritte (ohne KI)“.

Eigenes Werkzeug der Bibliothek Portolan (kein GhostWriter-Programm), liegt unter site/ und wird
deshalb bei keinem Update überschrieben.

Eingabe: eine Liste, getrennt durch Komma, Semikolon oder Zeilenumbruch. Jeder Eintrag ist
  - ein Buchbranch (`buch/test-apulien`) oder sein Slug (`test-apulien`),
  - die Nummer eines INITIAL-Issues (`1313` oder `#1313`) oder
  - der Name oder die ID einer Serie (`Adria`, `ser-revier-adria`): alle Bände der Serie.
Die Bände einer Serie und ihre INITIAL-Issues stehen in site/werkzeug/serien-gesamtuebersicht.json;
den Buchbranch liest das Skript aus der Zeile „Buchbranch `buch/…`“ des INITIAL-Issues.

Ausgabe (stdout): JSON-Liste [{slug, branch, initial, titel, serie, init}] für die Matrix des Workflows;
`init` (true/false) liest das Skript aus dem INITIAL-Issue wie die Serien-Gesamtübersicht (Prüfung der
Bandbeschreibung ist danach Pflicht).
Unbekannte Einträge und Branches, die es nicht gibt, stehen als Warnung auf stderr; Exit 1 nur ohne
brauchbaren Band.

  python3 site/werkzeug/initialisierung_baende.py --repo chillyconcane/Portolan "Apulien, buch/golf-von-tarent"
"""
import argparse
import json
import os
import re
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from serien_gesamtuebersicht import band_info  # noqa: E402
BRANCH = re.compile(r"Buchbranch\s+`(buch/[^`]+)`")


def gh(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"gh api {path}: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout)


def norm(s):
    return re.sub(r"[^a-z0-9äöüéèàç]+", "", s.lower())


def initial_issues(repo, nummern):
    """{nummer: (titel, buchbranch, initialisiert)} für die INITIAL-Issues aus der Serienliste."""
    out, unten, seite = {}, min(nummern), 1
    while True:
        batch = gh(f"repos/{repo}/issues?state=all&sort=created&direction=desc&per_page=100&page={seite}")
        for i in batch:
            if i["number"] in nummern:
                m = BRANCH.search(i.get("body") or "")
                out[i["number"]] = (i["title"], m[1] if m else "", bool(band_info(i)["init"]))
        if not batch or batch[-1]["number"] <= unten or len(out) == len(nummern):
            return out
        seite += 1


def branches(repo):
    r = subprocess.run(["git", "ls-remote", "--heads", f"https://github.com/{repo}.git", "buch/*"],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"git ls-remote: {r.stderr.strip()[:300]}")
    return {l.split("refs/heads/", 1)[1] for l in r.stdout.splitlines() if "refs/heads/" in l}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("auswahl")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "chillyconcane/Portolan"))
    ap.add_argument("--liste", help="zusätzlich eine Markdown-Liste der Bände an diese Datei anhängen")
    a = ap.parse_args()
    serien = json.load(open(os.path.join(HIER, "serien-gesamtuebersicht.json"), encoding="utf-8"))["serien"]
    zu_serie = {nr: s["titel"] for s in serien for nr in s["baende"]}
    issues = initial_issues(a.repo, set(zu_serie))
    nach_branch = {b: nr for nr, (_, b, _) in issues.items() if b}
    vorhanden = branches(a.repo)

    def band(branch, nr=None):
        nr = nr or nach_branch.get(branch)
        titel, _, init = issues.get(nr, ("", "", False)) if nr else ("", "", False)
        return dict(slug=branch.split("/", 1)[1], branch=branch, initial=nr or 0,
                    titel=titel or branch, serie=zu_serie.get(nr, ""), init=init)

    ergebnis, fehler = [], []
    for roh in re.split(r"[,;\n]+", a.auswahl):
        e = roh.strip()
        if not e:
            continue
        nr = e.lstrip("#")
        if nr.isdigit():
            nr = int(nr)
            if nr not in issues or not issues[nr][1]:
                fehler.append(f"{e}: kein INITIAL-Issue mit Buchbranch")
            else:
                ergebnis.append(band(issues[nr][1], nr))
            continue
        serie = [s for s in serien if norm(e) in (norm(s["titel"]), norm(s["id"]))]
        if serie:
            for nr in serie[0]["baende"]:
                if issues.get(nr, ("", "", False))[1]:
                    ergebnis.append(band(issues[nr][1], nr))
                else:
                    fehler.append(f"{serie[0]['titel']}: INITIAL-Issue #{nr} ohne Buchbranch")
            continue
        branch = e if e.startswith("buch/") else f"buch/{e}"
        if branch not in vorhanden:
            fehler.append(f"{e}: weder Buchbranch noch Serie noch INITIAL-Issue")
            continue
        ergebnis.append(band(branch))

    fehler += [f"{b['branch']}: Branch fehlt im Repository" for b in ergebnis if b["branch"] not in vorhanden]
    for f in fehler:
        print(f"::warning::{f}", file=sys.stderr)
    gesehen, eindeutig = set(), []
    for b in ergebnis:
        if b["branch"] in vorhanden and b["branch"] not in gesehen:
            gesehen.add(b["branch"])
            eindeutig.append(b)
    print(json.dumps(eindeutig, ensure_ascii=False))
    if a.liste:
        with open(a.liste, "a", encoding="utf-8") as f:
            for b in eindeutig:
                nr = f"#{b['initial']}" if b["initial"] else "ohne INITIAL-Issue"
                f.write(f"- `{b['branch']}` · {b['titel']} · {nr}\n")
            f.writelines(f"- Übersprungen: {x}\n" for x in fehler)
    sys.exit(0 if eindeutig else 1)


if __name__ == "__main__":
    main()
