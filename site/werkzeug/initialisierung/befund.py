#!/usr/bin/env python3
"""Befundliste editorial/<name>.yml schemagerecht führen, ohne YAML von Hand (Stolperstein Tarent: dreimal am Schema gescheitert).

  python3 befund.py <band> <name> neu --abschnitt <sec-…|1.6|book> --art fakt --schwere wesentlich \\
          --befund "…" [--richtung "…"] [--frage "…"]
  python3 befund.py <band> <name> setze b-002 [--status erledigt|offen|entschieden] [--befund "…"] [--richtung "…"] [--schwere …]
  python3 befund.py <band> <name> liste            eine Zeile je offenem Befund

<name> ist der Dateistamm unter editorial/, z. B. initialisierung-golf-von-tarent-2026-12-08. Fehlt die Datei, wird sie
mit `bericht: editorial/<name>.md` angelegt. Kennungen b-001, b-002 … vergibt das Skript; Art und Schweregrad werden
gegen das Schema geprüft (Abkürzungen: wes, ger, mit, blo; Arten wie im Schema, „position“/„bild“ → fakt/buchweit).
"""
import argparse, os, re, sys
import yaml

SCHWERE = ["gering", "mittel", "wesentlich", "blockierend"]
ARTEN = ["rechtschreibung", "zeichensetzung", "grammatik", "wiederholung", "satzbau", "sprache", "fakt",
         "kontinuitaet", "ton", "aufbau", "buchweit"]
ERSATZ = {"position": "fakt", "quelle": "fakt", "feuer": "fakt", "bild": "buchweit", "kontinuität": "kontinuitaet"}
STATUS = ["offen", "erledigt", "entschieden"]


def wahl(wert, erlaubt, was):
    if wert is None:
        return None
    w = ERSATZ.get(wert.lower(), wert.lower())
    treffer = [e for e in erlaubt if e.startswith(w)]
    if len(treffer) != 1:
        sys.exit(f"{was} „{wert}“ unbekannt; erlaubt: {', '.join(erlaubt)}")
    return treffer[0]


def abschnitt_id(band, wert):
    if wert == "book" or wert.startswith(("sec-", "mat-")):
        return wert
    cfg = yaml.safe_load(open(os.path.join(band, "ghostwriter.yml"), encoding="utf-8"))
    for ci, ch in enumerate(cfg["structure"]["chapters"], 1):
        for si, s in enumerate(ch["sections"], 1):
            if f"{ci}.{si}" == wert:
                return s["id"]
    sys.exit(f"Abschnitt {wert} nicht gefunden")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band"); ap.add_argument("name"); ap.add_argument("aktion", choices=["neu", "setze", "liste"])
    ap.add_argument("id", nargs="?")
    for o in ("abschnitt", "art", "schwere", "befund", "richtung", "frage", "status"):
        ap.add_argument("--" + o)
    a = ap.parse_args()
    name = re.sub(r"\.ya?ml$", "", os.path.basename(a.name))
    pfad = os.path.join(a.band, "editorial", name + ".yml")
    doc = yaml.safe_load(open(pfad, encoding="utf-8")) if os.path.exists(pfad) else None
    doc = doc or {"bericht": f"editorial/{name}.md", "befunde": []}
    bf = doc.setdefault("befunde", [])

    if a.aktion == "liste":
        offen = [b for b in bf if b.get("status") == "offen"]
        for b in offen:
            print(f"{b['id']} {b['abschnitt']} {b.get('schweregrad', '')} {b['art']}: {b['befund'][:110]}")
        print(f"{len(offen)} offen, {len(bf) - len(offen)} erledigt/entschieden")
        return
    if a.aktion == "neu":
        if not (a.abschnitt and a.art and a.befund):
            sys.exit("neu braucht --abschnitt, --art und --befund")
        nr = max([int(b["id"][2:]) for b in bf if re.match(r"^b-\d+$", str(b.get("id")))] or [0]) + 1
        e = {"id": f"b-{nr:03d}", "abschnitt": abschnitt_id(a.band, a.abschnitt), "art": wahl(a.art, ARTEN, "Art")}
        if a.schwere:
            e["schweregrad"] = wahl(a.schwere, SCHWERE, "Schweregrad")
        e["befund"] = a.befund
        for k in ("richtung", "frage"):
            if getattr(a, k):
                e[k] = getattr(a, k)
        e["status"] = wahl(a.status or "offen", STATUS, "Status")
        bf.append(e)
    else:
        e = next((b for b in bf if b["id"] == a.id), None) or sys.exit(f"{a.id} nicht gefunden")
        if a.status:
            e["status"] = wahl(a.status, STATUS, "Status")
        if a.schwere:
            e["schweregrad"] = wahl(a.schwere, SCHWERE, "Schweregrad")
        for k in ("befund", "richtung", "frage"):
            if getattr(a, k):
                e[k] = getattr(a, k)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=120)
    print(f"{e['id']} {e['status']} → {os.path.relpath(pfad, a.band)} ({len(bf)} Befunde)")


if __name__ == "__main__":
    main()
