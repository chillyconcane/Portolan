#!/usr/bin/env python3
"""Abschnitte für die Initialisierung öffnen oder (nach Peters Freigabe) wieder abschließen, ohne YAML von Hand.

  python3 freigabe.py <band> status                              Kurzliste: offen / abgeschlossen / Fingerabdruck alt
  python3 freigabe.py <band> oeffnen  <ids|nummern|alle> --grund "…"   Abschlüsse zurücknehmen (für Bearbeitung)
  python3 freigabe.py <band> schliessen <ids|nummern> --grund "…"      Abschluss mit Fingerabdruck eintragen

Öffnen: hängt je abgeschlossenem Abschnitt einen Eintrag `kind: section, action: revoked` an approvals.yml an und
setzt im Kopf `status: revision`, `approvals.section: false`. Fehlt die Schreibfreigabe, wird sie nicht erteilt,
sondern gemeldet.
Schließen: nur mit ausdrücklicher Freigabe durch Peter (Abschnittsfreigabe) oder nach der Bildregel des Projekts
(Abschnitt war nur für einen Bildverweis geöffnet). Trägt `action: granted` mit `content_sha256=<Manuskript>` ein,
genau wie validate_project.py ihn prüft, und setzt `status: approved`, `approvals.section: true`.

Abschnitte: Kennung (sec-…), Nummer (2.1) oder „alle“. Ausgabe: eine Zeile je Aufruf.
"""
import argparse, datetime, hashlib, os, re, subprocess, sys
import yaml

FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def sections(band):
    cfg = yaml.safe_load(open(os.path.join(band, "ghostwriter.yml"), encoding="utf-8"))
    out = []
    for ci, ch in enumerate(cfg["structure"]["chapters"], 1):
        for si, s in enumerate(ch["sections"], 1):
            out.append(dict(id=s["id"], nr=f"{ci}.{si}", path=os.path.join(band, s["path"])))
    return out


def manuscript(text):
    body = text[FM.match(text).end():]
    return body.split("\n## Manuskript\n", 1)[1].strip() if "\n## Manuskript\n" in body else ""


def set_head(path, status, section_ok):
    text = open(path, encoding="utf-8").read()
    m = FM.match(text)
    head = m.group(1)
    head = re.sub(r"(?m)^status: .*$", f"status: {status}", head)
    head = re.sub(r"(?m)^(  section:) .*$", rf"\1 {'true' if section_ok else 'false'}", head)
    open(path, "w", encoding="utf-8").write(f"---\n{head}\n---\n" + text[m.end():])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("band"); ap.add_argument("aktion", choices=["status", "oeffnen", "schliessen"])
    ap.add_argument("auswahl", nargs="*"); ap.add_argument("--grund", default="", help="note beim Öffnen; beim Schließen nur für den Commit")
    ap.add_argument("--von", default="chat", help="Eintrag „by“ (Vorgabe chat)")
    a = ap.parse_args()
    secs = sections(a.band)
    apath = os.path.join(a.band, "approvals.yml")
    raw = open(apath, encoding="utf-8").read() if os.path.exists(apath) else "entries:\n"
    data = yaml.safe_load(raw) or {"entries": []}
    latest = {}
    for e in data.get("entries") or []:
        latest[(e["kind"], e["id"])] = e

    def zustand(s):
        text = open(s["path"], encoding="utf-8").read()
        head = yaml.safe_load(FM.match(text).group(1))
        rec = latest.get(("section", s["id"]))
        zu = bool(rec and rec["action"] == "granted")
        dig = hashlib.sha256(manuscript(text).encode("utf-8")).hexdigest()
        alt = zu and rec.get("note") != "content_sha256=" + dig
        schreib = bool((head.get("approvals") or {}).get("writing"))
        return zu, alt, dig, schreib

    if a.aktion == "status":
        zs = {s["nr"]: zustand(s) for s in secs}
        zu = [n for n, z in zs.items() if z[0]]
        alt = [n for n, z in zs.items() if z[1]]
        ohne = [n for n, z in zs.items() if not z[3]]
        print(f"{len(secs)} Abschnitte: {len(zu)} abgeschlossen ({', '.join(zu) or '–'}), {len(secs) - len(zu)} offen; "
              f"Fingerabdruck veraltet: {', '.join(alt) or '–'}; ohne Schreibfreigabe: {', '.join(ohne) or '–'}")
        return
    if not a.auswahl:
        sys.exit("Abschnitte angeben (Kennung, Nummer oder „alle“)")
    if a.aktion == "oeffnen" and not a.grund:
        sys.exit("--grund fehlt (wird als note eingetragen)")
    want = secs if a.auswahl == ["alle"] else [s for s in secs if s["id"] in a.auswahl or s["nr"] in a.auswahl]
    if a.aktion == "schliessen" and a.auswahl == ["alle"]:
        sys.exit("Schließen nur für ausdrücklich genannte Abschnitte")
    commit = subprocess.run(["git", "-C", a.band, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    jetzt = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    neu, betroffen, ohne_schreib = [], [], []
    for s in want:
        zu, alt, dig, schreib = zustand(s)
        if a.aktion == "oeffnen" and zu:
            neu.append(dict(kind="section", action="revoked", id=s["id"], at=jetzt, by=a.von, commit=commit, note=a.grund))
            set_head(s["path"], "revision", False)
            betroffen.append(s["nr"])
        elif a.aktion == "schliessen" and (not zu or alt):
            neu.append(dict(kind="section", action="granted", id=s["id"], at=jetzt, by=a.von, commit=commit,
                            note=f"content_sha256={dig}"))
            set_head(s["path"], "approved", True)
            betroffen.append(s["nr"])
        if a.aktion == "oeffnen" and not schreib:
            ohne_schreib.append(s["nr"])
    if neu:
        block = yaml.safe_dump(neu, allow_unicode=True, sort_keys=False, width=200)
        open(apath, "a", encoding="utf-8").write(("" if raw.endswith("\n") else "\n") + block)
    wort = "geöffnet" if a.aktion == "oeffnen" else "abgeschlossen"
    msg = f"{len(betroffen)} {wort} ({', '.join(betroffen) or '–'}), {len(want) - len(betroffen)} unverändert"
    if ohne_schreib:
        msg += f"; ohne Schreibfreigabe (Peter fragen): {', '.join(ohne_schreib)}"
    print(msg)


if __name__ == "__main__":
    main()
