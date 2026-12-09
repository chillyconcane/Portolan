#!/usr/bin/env python3
"""Vorprüfung „Ausführlichkeit“ je Abschnitt (ohne KI, ohne Netz): findet Abschnitte, die auffällig knapp sind.

Eigenes Werkzeug der Bibliothek Portolan (kein GhostWriter-Programm). Ergebnis ist immer ein **Hinweis**, nie ein
Fehler: Ein kurzer Abschnitt kann richtig sein, wenn der Gegenstand klein ist oder die Quellen nichts weiter
hergeben. Die fachliche Entscheidung trifft das Strukturlektorat (Prüfpunkt „Ausführlichkeit“,
`site/PORTOLAN-REVIERUEBERSICHTEN.md`, Abschnitt 8). Strecken heißt belegbare Angaben ergänzen, nie Fülltext.

Gezählt werden die Wörter im Teil `## Manuskript` ohne Überschriften, Kommentare und Bildzeilen.
Regeln (Schwellen unten als Konstanten):
  - band:   weniger als 50 % des Medians der Abschnitte desselben Bandes (Band mit mindestens 5 Abschnitten)
  - serie:  weniger als 50 % des Medians der Serie (nur mit --git, weil dafür alle Buchbranches nötig sind)
  - ort:    ein Ort (`###`) mit weniger als 25 Wörtern
  - liste:  ein Ort oder Abschnitt (ab 40 Wörtern) besteht zu mehr als 70 % aus Listen oder Tabellen
            (`###`-Teile zu Feuern, Funk, Behörden, Kontakten und Lotsen sind bei beiden Regeln ausgenommen)
  - auszug: mit --auszug <bandauszug>: die Quellstellen des Abschnitts sind mindestens dreimal so lang wie der Text
            und der Text liegt unter dem Bandmedian (die Quellen gäben vermutlich mehr her)

Aufruf:
  python3 ausfuehrlichkeit.py <band-checkout> [--auszug <bandauszuege/band>]   (ein Band)
  python3 ausfuehrlichkeit.py --git <repo-checkout> [--remote origin] [--md bericht.md]
                                                     (alle buch/*-Branches mit Serienvergleich, nur lesen)
Vom Prüfbericht (initialisierung_pruefen.py, Zeile „Ausführlichkeit“) benutzt. Exit immer 0.
"""
import argparse, collections, glob, os, re, statistics, subprocess, sys
import yaml

ANTEIL_BAND = 0.5
ANTEIL_SERIE = 0.5
MIN_ABSCHNITTE = 5
MIN_ORT = 25
LISTE_ANTEIL = 0.7
LISTE_AB = 40
AUSZUG_FAKTOR = 3
# Teilüberschriften, bei denen Kürze oder Liste die Regel ist (Feuer, Funk, Behörden, Kontakte)
AUSNAHME = re.compile(r"Feuer|Kennung|Funk|Kontakt|Behörde|Hafenamt|Lotsen", re.I)

WORT = re.compile(r"\w+")
LISTE = re.compile(r"\s*([-*+]|\d+\.)\s|\s*\|")


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    try:
        return yaml.safe_load(text.split("---", 2)[1]) or {}
    except yaml.YAMLError:
        return {}


def abschnitt(text):
    """Kennzahlen eines Abschnitts aus dem Dateitext."""
    fm = frontmatter(text)
    teil = text.split("\n## Manuskript", 1)[1] if "\n## Manuskript" in text else ""
    teil = re.sub(r"<!--.*?-->", "", teil, flags=re.S)
    woerter = liste = 0
    orte, ort = [], None
    for z in teil.split("\n")[1:]:
        if not z.strip() or z.lstrip().startswith("!["):
            continue
        if z.startswith("### "):
            ort = {"name": z[4:].strip(), "woerter": 0, "liste": 0}
            orte.append(ort)
            continue
        if z.startswith("#"):
            continue
        n = len(WORT.findall(z))
        ist_liste = bool(LISTE.match(z))
        woerter += n
        liste += n if ist_liste else 0
        if ort is not None:
            ort["woerter"] += n
            ort["liste"] += n if ist_liste else 0
    return {"id": fm.get("id"), "nummer": str(fm.get("number") or "?"), "titel": fm.get("title") or "",
            "status": fm.get("status"), "woerter": woerter, "liste": liste, "orte": orte}


def _nr(s):
    return tuple(int(x) if x.isdigit() else 0 for x in s["nummer"].split("."))


def lade_band(band_dir):
    out = []
    for f in glob.glob(os.path.join(band_dir, "chapters", "*", "sections", "*.md")):
        out.append(abschnitt(open(f, encoding="utf-8").read()))
    return sorted(out, key=_nr)


def auszug_woerter(auszug_dir):
    """{Abschnitts-ID: Wörter der Quellstellen} aus einem Bandauszug (bandauszug.py)."""
    res = {}
    for f in glob.glob(os.path.join(auszug_dir or "", "abschnitte", "*.md")):
        t = open(f, encoding="utf-8").read()
        m = re.search(r"Abschnitt `([^`]+)`", t)
        if m:
            q = t.split("\n## Quellstellen", 1)[1] if "\n## Quellstellen" in t else ""
            res[m.group(1)] = len(WORT.findall(q))
    return res


def median(werte):
    werte = [w for w in werte if w > 0]
    return statistics.median(werte) if werte else 0


def pruefe(abschnitte, serien_median=None, auszug=None):
    """Liste von (Abschnitt, [Befund]) für alle Abschnitte mit mindestens einem Befund."""
    bm = median(s["woerter"] for s in abschnitte) if len(abschnitte) >= MIN_ABSCHNITTE else 0
    out = []
    for s in abschnitte:
        w, bef = s["woerter"], []
        if w == 0:
            bef.append("kein Manuskripttext")
        if bm and 0 < w < ANTEIL_BAND * bm:
            bef.append(f"{w} Wörter, {round(100 * w / bm)} % des Bandmedians {round(bm)}")
        if serien_median and 0 < w < ANTEIL_SERIE * serien_median:
            bef.append(f"{w} Wörter, {round(100 * w / serien_median)} % des Serienmedians {round(serien_median)}")
        orte = [o for o in s["orte"] if not AUSNAHME.search(o["name"])]
        knapp = [o["name"] for o in orte if o["woerter"] < MIN_ORT]
        if knapp:
            bef.append(f"Ort unter {MIN_ORT} Wörtern: {', '.join(knapp[:4])}{' …' if len(knapp) > 4 else ''}")
        nur_liste = [o["name"] for o in orte
                     if o["woerter"] >= MIN_ORT and o["liste"] > LISTE_ANTEIL * o["woerter"]]
        if nur_liste:
            bef.append(f"Ort fast nur Aufzählung: {', '.join(nur_liste[:4])}{' …' if len(nur_liste) > 4 else ''}")
        elif not s["orte"] and w >= LISTE_AB and s["liste"] > LISTE_ANTEIL * w:
            bef.append(f"Abschnitt zu {round(100 * s['liste'] / w)} % Aufzählung")
        if auszug and s["id"] in auszug and bm and w < bm and auszug[s["id"]] >= AUSZUG_FAKTOR * max(w, 1):
            bef.append(f"Quellstellen im Bandauszug {auszug[s['id']]} Wörter, Text {w}")
        if bef:
            out.append((s, bef))
    return out


def zeilen(befunde):
    return [f"{s['nummer']} {s['titel']}: {'; '.join(b)}" for s, b in befunde]


# --- alle Buchbranches -------------------------------------------------------------------------------------------

def _git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True).stdout


def lade_git(repo, remote="origin"):
    """{Branch: [Abschnitte]} für alle <remote>/buch/*-Branches, gelesen ohne Checkout."""
    refs = _git(repo, "for-each-ref", "--format=%(refname:short)", f"refs/remotes/{remote}/buch").split()
    p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    baende = {}
    for ref in refs:
        branch = ref.split("/", 1)[1]
        dateien = [f for f in _git(repo, "ls-tree", "-r", "-z", "--name-only", ref).split("\0")
                   if re.match(r"chapters/[^/]+/sections/[^/]+\.md$", f)]
        liste = []
        for f in dateien:
            p.stdin.write(f"{ref}:{f}\n".encode()); p.stdin.flush()
            kopf = p.stdout.readline().split()
            if len(kopf) < 3 or kopf[1] != b"blob":
                continue
            daten = p.stdout.read(int(kopf[2])); p.stdout.read(1)
            liste.append(abschnitt(daten.decode("utf-8", "replace")))
        baende[branch] = sorted(liste, key=_nr)
    p.stdin.close(); p.wait()
    return baende


def serien_zuordnung(repo):
    """{Branch: Serien-ID} aus series/*/series.yml des Checkouts."""
    res = {}
    for f in glob.glob(os.path.join(repo, "series", "*", "series.yml")):
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        for v in d.get("volumes") or []:
            res[v] = d.get("id")
    return res


def uebersicht(repo, remote="origin"):
    baende = lade_git(repo, remote)
    serie = serien_zuordnung(repo)
    nach_serie = collections.defaultdict(list)
    for b, secs in baende.items():
        nach_serie[serie.get(b, "ohne Serie")] += [s["woerter"] for s in secs]
    sm = {k: median(v) for k, v in nach_serie.items()}
    res = {}
    for b, secs in baende.items():
        s_id = serie.get(b, "ohne Serie")
        if s_id == "ser-archiv":
            continue
        res[b] = (s_id, secs, pruefe(secs, sm.get(s_id)))
    return res, sm


def bericht_git(res, sm):
    n_sec = sum(len(secs) for _, secs, _ in res.values())
    n_bef = sum(len(bef) for _, _, bef in res.values())
    art = collections.Counter()
    for _, _, bef in res.values():
        for _, bs in bef:
            for x in bs:
                art["Bandmedian" if "Bandmedians" in x else "Serienmedian" if "Serienmedians" in x else
                    "Ort knapp" if x.startswith("Ort unter") else "Aufzählung" if "Aufzählung" in x else
                    "leer" if x.startswith("kein") else "Auszug"] += 1
    L = [f"# Vorprüfung Ausführlichkeit: alle Buchbranches", "",
         f"{len(res)} Bände (ohne Archiv), {n_sec} Abschnitte, davon {n_bef} mit Hinweis "
         f"({', '.join(f'{k} {v}' for k, v in art.most_common())}). Hinweise, keine Fehler.", "",
         "| Serie | Median Wörter | Bände | Abschnitte | mit Hinweis |", "|---|---|---|---|---|"]
    per = collections.defaultdict(lambda: [0, 0, 0])
    for b, (s_id, secs, bef) in res.items():
        per[s_id][0] += 1; per[s_id][1] += len(secs); per[s_id][2] += len(bef)
    for s_id, (nb, ns, nh) in sorted(per.items()):
        L.append(f"| {s_id} | {round(sm.get(s_id, 0))} | {nb} | {ns} | {nh} |")
    L += ["", "## Je Band", ""]
    for b, (s_id, secs, bef) in sorted(res.items()):
        if bef:
            L.append(f"### {b} ({len(bef)} von {len(secs)}, Bandmedian "
                     f"{round(median(s['woerter'] for s in secs))})")
            L += [f"- {z}" for z in zeilen(bef)] + [""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band", nargs="?")
    ap.add_argument("--auszug", help="Bandauszug (Ordner mit abschnitte/*.md) für den Quellvergleich")
    ap.add_argument("--git", help="Repo-Checkout: alle buch/*-Branches mit Serienvergleich")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--md", help="mit --git: Bericht in diese Datei schreiben")
    a = ap.parse_args()
    if a.git:
        res, sm = uebersicht(a.git, a.remote)
        txt = bericht_git(res, sm)
        if a.md:
            open(a.md, "w", encoding="utf-8").write(txt + "\n")
            print(txt.split("\n\n")[1])
        else:
            print(txt)
        return
    if not a.band:
        ap.error("Band-Checkout oder --git angeben")
    secs = lade_band(a.band)
    bef = pruefe(secs, auszug=auszug_woerter(a.auszug) if a.auszug else None)
    print(f"{len(secs)} Abschnitte, Bandmedian {round(median(s['woerter'] for s in secs))} Wörter, "
          f"{len(bef)} mit Hinweis")
    print("\n".join(f"- {z}" for z in zeilen(bef)))


if __name__ == "__main__":
    main()
