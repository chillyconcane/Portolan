#!/usr/bin/env python3
"""Prüfung der Band- und Serienbeschreibungen (ohne KI, ohne Netz).

Teil des Prüfberichts der Initialisierung (initialisierung_pruefen.py), kein eigener Prüflauf.
Geprüft werden in `ghostwriter.yml` des Bandes `project.description` und `project.description_short`
und, falls die Serie gefunden wird, `description` in `series/<id>/series.yml`:

  a) Platzhalter: Strukturversuch, Versuchsband, Noch nicht initialisiert, Initialisierungs-PR, Inhalte folgen,
     TODO, [PLATZHALTER…]
  b) interne Begriffe: Branch- und Archivnamen (buch/…, archiv/…), Quellband, Vorgängerserie/-band,
     Issue- und PR-Nummern (#123, PR 123), „interne Belegführung“, „Prüfgrenzen“, Arbeitsstand-Vermerke
  c) Mindestlänge: Bandbeschreibung ab 300 Zeichen, Serienbeschreibung ab 500 Zeichen
     (die Kurzfassung hat keine Mindestlänge, wird aber auf a und b geprüft)

Vor der Initialisierung sind Befunde Hinweise, damit unfertige Bände den Bericht nicht rot machen;
mit `pflicht=True` (Stufe abschluss bzw. initialisierter Band) sind es Fehler.

Allein aufrufbar, z. B. für eine Übersicht über alle Buchbranches:
  python3 beschreibung.py <band-checkout> [--branch buch/…] [--serien <ordner series>]
  python3 beschreibung.py --git <repo-checkout> [--remote origin]   (alle buch/*-Branches, nur lesen)
"""
import argparse, glob, os, re, subprocess, sys
import yaml

MIN_BAND = 300
MIN_SERIE = 500

PLATZHALTER = [
    (r"Strukturversuch", "Platzhalter „Strukturversuch“"),
    (r"Versuchsband", "Platzhalter „Versuchsband“"),
    (r"[Nn]och nicht initialisiert", "Arbeitsstand „noch nicht initialisiert“"),
    (r"Initialisierungs-?PR", "Verweis auf den Initialisierungs-PR"),
    (r"Inhalte folgen", "Arbeitsstand „Inhalte folgen“"),
    (r"\bTODO\b|\bFIXME\b|\bTBD\b", "TODO"),
    (r"\[PLATZHALTER[^\]]*\]", "Platzhalter [PLATZHALTER]"),
]
INTERN = [
    (r"\bbuch/[\w./-]+", "Branchname buch/…"),
    (r"\barchiv/[\w./-]+", "Archiv-Tag archiv/…"),
    (r"\bghostwriter/[\w./-]+", "Arbeitsbranch ghostwriter/…"),
    (r"Quellbands?\b|Quellkapitel|Quellabschnitt", "Verweis auf den Quellband"),
    (r"Vorgänger(?:serie|band|bände)", "Verweis auf die Vorgängerserie"),
    (r"(?<![\w&])#\d{2,}\b", "Issue- oder PR-Nummer"),
    (r"\b(?:PR|Pull Request|Issue)\s*#?\d+", "Issue- oder PR-Nummer"),
    (r"interne[rn]? Belegführung", "Werkstattbegriff „interne Belegführung“"),
    (r"Prüfgrenzen", "Werkstattbegriff „Prüfgrenzen“"),
    (r"Querverweise und redaktionelle Übergänge", "Bearbeitungsvermerk"),
    (r"\bNachlauf\b|\bNacharbeit\b|INITIAL-Issue|NACHARBEIT-Issue", "Werkstattbegriff (Nachlauf/Nacharbeit/Issue)"),
]


def befunde(text, mindest=None):
    """Liste der Befunde (Kurztexte) für einen Beschreibungstext."""
    text = (text or "").strip()
    out = []
    if not text:
        return ["fehlt"]
    for rx, lab in PLATZHALTER + INTERN:
        if re.search(rx, text) and lab not in out:
            out.append(lab)
    if mindest and len(text) < mindest:
        out.append(f"zu kurz ({len(text)} von mindestens {mindest} Zeichen)")
    return out


def pruefe_projekt(project):
    """{Feld: [Befunde]} für project.description und project.description_short (nur Felder mit Befund)."""
    project = project or {}
    res = {}
    lang = project.get("description") or ""
    b = befunde(lang, MIN_BAND)
    if b:
        res["description"] = b
    kurz = project.get("description_short") or ""
    if kurz.strip():
        b = [x for x in befunde(kurz) if x != "fehlt"]
        if b:
            res["description_short"] = b
    return res


def serie_zu_branch(serien_ordner, branch):
    """(Pfad, Daten) der series.yml, deren volumes den Buchbranch enthält, sonst (None, None)."""
    if not (serien_ordner and branch):
        return None, None
    for f in sorted(glob.glob(os.path.join(serien_ordner, "*", "series.yml"))):
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        if branch in (d.get("volumes") or []):
            return f, d
    return None, None


def pruefe_serie(daten):
    b = befunde((daten or {}).get("description") or "", MIN_SERIE)
    return {"series.description": b} if b else {}


def pruefe_band(band_dir, branch=None, serien_ordner=None):
    """Alle Befunde eines Band-Checkouts: {Feld: [Befunde]}; Serie nur, wenn sie gefunden wird."""
    cfg = yaml.safe_load(open(os.path.join(band_dir, "ghostwriter.yml"), encoding="utf-8")) or {}
    res = pruefe_projekt(cfg.get("project"))
    _, serie = serie_zu_branch(serien_ordner, branch)
    if serie:
        res.update(pruefe_serie(serie))
    return res


def zeilen(res):
    return [f"{feld}: {', '.join(b)}" for feld, b in res.items()]


def _git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True).stdout


def uebersicht_git(repo, remote="origin"):
    """Alle Buchbranches eines Checkouts lesen (git show, nichts auschecken)."""
    refs = [r for r in _git(repo, "for-each-ref", "--format=%(refname:short)", f"refs/remotes/{remote}/buch").split() if r]
    archiv = set()
    for f in glob.glob(os.path.join(repo, "series", "*", "series.yml")):
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        if d.get("id") == "ser-archiv":
            archiv.update(d.get("volumes") or [])
    ergebnis = {}
    for ref in refs:
        branch = ref.split("/", 1)[1]
        if branch in archiv:
            continue
        try:
            cfg = yaml.safe_load(_git(repo, "show", f"{ref}:ghostwriter.yml")) or {}
        except yaml.YAMLError:
            ergebnis[branch] = {"ghostwriter.yml": ["nicht lesbar"]}
            continue
        ergebnis[branch] = pruefe_projekt(cfg.get("project"))
    serien = {}
    for f in sorted(glob.glob(os.path.join(repo, "series", "*", "series.yml"))):
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        if d.get("id") != "ser-archiv":
            serien[d.get("id") or f] = pruefe_serie(d)
    return ergebnis, serien


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band", nargs="?")
    ap.add_argument("--branch"); ap.add_argument("--serien")
    ap.add_argument("--git", help="Repo-Checkout: alle buch/*-Branches und series/ prüfen")
    ap.add_argument("--remote", default="origin")
    a = ap.parse_args()
    if a.git:
        baende, serien = uebersicht_git(a.git, a.remote)
        mit = {b: r for b, r in baende.items() if r}
        print(f"Bände: {len(baende)}, mit Befund {len(mit)}; Serien: {len(serien)}, mit Befund {sum(1 for r in serien.values() if r)}")
        for b, r in sorted(mit.items()):
            print(f"- {b}: " + "; ".join(zeilen(r)))
        for s, r in sorted(serien.items()):
            if r:
                print(f"- Serie {s}: " + "; ".join(zeilen(r)))
        return
    if not a.band:
        ap.error("Band-Checkout oder --git angeben")
    res = pruefe_band(a.band, a.branch, a.serien)
    print("\n".join(zeilen(res)) or "Beschreibungen ohne Befund")


if __name__ == "__main__":
    main()
