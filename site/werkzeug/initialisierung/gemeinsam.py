"""Gemeinsame Hilfen der Initialisierungswerkzeuge (nur lesend, ohne Netz, ohne KI).

Band laden, Quellextrakte laden, Druckseiten, Namensnormalisierung, Entfernungen.
Die Quellextrakte liegen fest unter /mnt/project-files/quellen-extrakt/ (siehe STAND.md dort).
"""
import collections, glob, json, math, os, re, unicodedata

EXTRAKT = os.environ.get("QUELLEN_EXTRAKT", "/mnt/project-files/quellen-extrakt")

# Quell-IDs wie in sources/sources.yml der Bände
SRC_ID = {
    "pub131-2025.pdf": "src-nga-pub131-2025",
    "pub132-2020.pdf": "src-nga-pub132-2020-stand2024",
    "pub132-2011.pdf": "src-nga-pub132-2011",
}
SRC_KURZ = {
    "pub131-2025.pdf": "Pub. 131 (2025)",
    "pub132-2020.pdf": "Pub. 132 (2020, Stand 2024)",
    "pub132-2011.pdf": "Pub. 132 (2011)",
}
LOL_ID = "src-nga-pub113-2025-11"

# Allgemeine Wörter, die keinen Ort bezeichnen (für Namensabgleich)
GENERIC = set("""otok otocic otoci rt uvala luka zaljev kanal hrid plicina vrata pristaniste sveti sveta greben grebeni
marina porto punta capo isola golfo torre fiume scoglio secca kep gjiri ishull ormos ormiskos limin limani kolpos akra
nisos nisis vrachos kavos agios agia bucht insel hafen kap the and of light lights harbor harbour port bay cape point
island islands islet rock rocks shoal bank channel road roads anchorage entrance mole breakwater pier quay jetty basin
north south east west northern southern eastern western inner outer head side near about front rear range beacon buoy
spar elbow root extremity summit tower dolphin quay wharf berth pier approach articulated starboard
semaphore pilot church platform meters forte fort fortezza castello cardinal special safe water danger isolated leading""".split())

COORD = re.compile(r"(\d{1,2})°\s?(\d{1,2}(?:[.,]\d+)?)['′]\s?([NS])\.?,?\s*(\d{1,3})°\s?(\d{1,2}(?:[.,]\d+)?)['′]\s?([EOW])")


def norm(s):
    s = (s or "").replace("’", "'").replace("‘", "'")
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def slug(s):
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("Ä", "Ae"), ("Ö", "Oe"), ("Ü", "Ue")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", norm(s)).strip("-")


def dist_nm(a, b):
    dlat = (a[0] - b[0]) * 60
    dlon = (a[1] - b[1]) * 60 * math.cos(math.radians((a[0] + b[0]) / 2))
    return math.hypot(dlat, dlon)


def coords_de(text):
    """Koordinaten im deutschen Lesetext (44°43′N, 14°45′E bzw. 44°43,5'N 14°45'O)."""
    out = []
    for m in COORD.finditer(text or ""):
        lat = int(m[1]) + float(m[2].replace(",", ".")) / 60
        lon = int(m[4]) + float(m[5].replace(",", ".")) / 60
        out.append(dict(text=m[0], lat=round(lat if m[3] == "N" else -lat, 5),
                        lon=round(-lon if m[6] == "W" else lon, 5)))
    return out


def ddm(lat, lon):
    def f(v, p, n):
        a = abs(v); g = int(a); m = (a - g) * 60
        return f"{g}°{m:04.1f}′{p if v >= 0 else n}".replace(".", ",")
    return f"{f(lat, 'N', 'S')} {f(lon, 'E', 'W')}"


# ---------------------------------------------------------------- Band

def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    import yaml
    return (yaml.safe_load(m[1]) or {}), text[m.end():]


def load_band(path):
    """Abschnitte des Bandes: id, number, title, file, body (Manuskript), research, headings."""
    secs = []
    for f in sorted(glob.glob(os.path.join(path, "chapters/*/sections/*.md"))):
        raw = open(f, encoding="utf-8").read()
        fm, rest = frontmatter(raw)
        body = rest.split("## Manuskript", 1)[1] if "## Manuskript" in rest else ""
        rech = re.search(r"## Recherche[^\n]*\n(.*?)(?=\n## )", rest, re.S)
        heads = []
        for i, line in enumerate(body.split("\n")):
            m = re.match(r"(#{3,4})\s+(.+?)\s*$", line)
            if m:
                heads.append(dict(level=len(m[1]), text=m[2]))
        secs.append(dict(id=fm.get("id") or os.path.basename(f), number=str(fm.get("number", "?")),
                         title=fm.get("title", ""), status=fm.get("status"), file=os.path.relpath(f, path),
                         body=body.strip(), research=rech[1].strip() if rech else "", headings=heads))
    secs.sort(key=lambda s: tuple(int(x) for x in re.findall(r"\d+", s["number"])) or (999,))
    return secs


def load_places(path):
    f = os.path.join(path, "story/places.yml")
    if not os.path.exists(f):
        return []
    import yaml
    return (yaml.safe_load(open(f, encoding="utf-8")) or {}).get("places", []) or []


def band_name(path):
    f = os.path.join(path, "ghostwriter.yml")
    if os.path.exists(f):
        import yaml
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        return (d.get("project") or {}).get("title") or d.get("title") or os.path.basename(path)
    return os.path.basename(path)


# ---------------------------------------------------------------- Quellen

_seiten = {}


def _load_seiten():
    if not _seiten:
        f = os.path.join(EXTRAKT, "seiten.json")
        if os.path.exists(f):
            for src, m in json.load(open(f)).items():
                _seiten[src] = {int(k): v for k, v in m.items()}


def printed(src, pdf, fallback=None):
    _load_seiten()
    m = _seiten.get(src)
    if m:
        if pdf in m:
            return m[pdf]
        k = min(m, key=lambda x: abs(x - pdf))
        return pdf + m[k] - k
    return fallback


def load_sources(names=("pub131", "pub132")):
    """Quellabschnitte gruppiert: {(datei, abschnitt): {sector, paras[], pdf{}, pages{}}} und Bilder je PDF-Seite."""
    secs = collections.OrderedDict()
    images = collections.defaultdict(list)
    for n in names:
        d = json.load(open(os.path.join(EXTRAKT, n + ".json")))
        src = d["source"]
        for p in d["paragraphs"]:
            if p.get("kind") != "text" or not p.get("section") or p.get("index_page"):
                continue
            if p.get("sector") in ("Glossaries", "Index—Gazetteer"):
                continue
            k = (src, p["section"])
            s = secs.setdefault(k, dict(src=src, section=p["section"], sector=p.get("sector"), paras=[], pdf=set(), pages=set()))
            s["paras"].append(p)
            s["pdf"].add(p["pdf_page"])
            pp = printed(src, p["pdf_page"], p.get("printed_page"))
            if pp:
                s["pages"].add(pp)
        for im in d.get("images", []):
            images[(src, im["pdf_page"])].append(dict(im, src=src))
    # Sammelabschnitte über mehr als 10 Seiten (Vorspann, Tabellen) taugen nicht zur Zuordnung
    for k in [k for k, v in secs.items() if len(v["pdf"]) > 10]:
        del secs[k]
    return secs, images


_SUB = re.compile(r"^\s*[\d.]+\s+-")


def regroup_lights(lights):
    """Gruppen der List of Lights neu bilden (Stolperstein Tarent/Venedig).

    Der Extrakt hängt die letzte Großbuchstaben-Überschrift an alle folgenden Feuer,
    auch an eigenständige Einträge ohne Spiegelstrich und deren Unterpunkte
    (Lignano unter PORTO DI LIDO, Sibari unter CROTONE, Porto Cesareo unter TARANTO).
    Regel des Verzeichnisses: Ein Eintrag ohne „-“ ist ein eigener Ort; Einträge mit
    „-“ gehören zum letzten eigenen Ort oder zur letzten neuen Überschrift darüber.
    Innere Gruppen des Extrakts in Kleinschreibung („Punta Rondinella / W. side“) bleiben.
    """
    last_upper, parent = None, None
    for l in lights:
        fn = l.get("full_name") or l.get("name") or ""
        name = l.get("name") or fn.split(" / ")[-1]
        hdr = fn.split(" / ")[0] if " / " in fn else None
        sub = bool(_SUB.match((l.get("raw") or [""])[0]))
        if hdr and hdr.isupper() and hdr != last_upper:
            last_upper = parent = hdr                # neue Überschrift
        if not sub:
            parent = name                            # eigenständiger Ort
            l["group"], l["full_name"] = None, name
        elif hdr and not hdr.isupper():
            l["group"] = hdr                         # innere Gruppe aus dem Extrakt
        else:
            l["group"] = parent
            l["full_name"] = f"{parent} / {name}" if parent else name
    return lights


def load_lights():
    return regroup_lights(json.load(open(os.path.join(EXTRAKT, "pub113.json"))))


TOK = re.compile(r"\b[A-ZÀ-ÝČĆŠŽĐ][\wÀ-žčćšžđ'’]{3,}")


def name_tokens(text):
    return {norm(w) for w in TOK.findall(text or "") if norm(w) not in GENERIC}


CIT = re.compile(r"\[@(src-nga-pub13[12][\w-]*)\s*,\s*Abs(?:chn)?\.\s*([\d.\s–,-]+?)(?:,\s*S\.|\])")


def cited_sections(text):
    """Zitierte Abschnitte im alten Markerformat [@src-nga-pub131-2025, Abschn. 16.7–16.8, S. …]."""
    out = set()
    rev = {v: k for k, v in SRC_ID.items()}
    for src, rng in CIT.findall(text or ""):
        f = rev.get(src) or ("pub131-2025.pdf" if "131" in src else "pub132-2020.pdf")
        for part in re.split(r",\s*", rng.strip(" ,")):
            a, _, b = part.replace("-", "–").partition("–")
            a, b = a.strip(), (b or a).strip()
            if not re.fullmatch(r"\d+\.\d+", a) or not re.fullmatch(r"\d+\.\d+", b):
                continue
            ch, x = a.split("."); _, y = b.split(".")
            for i in range(int(x), int(y) + 1):
                out.add((f, f"{ch}.{i}"))
    return out


def light_tokens(l):
    """Eigennamen des Feuers (Teil nach dem letzten „/“, sonst die Gruppe), ohne Gattungswörter."""
    parts = (l.get("full_name") or l.get("name") or "").split(" / ")
    own = {w for w in name_tokens(parts[-1]) if len(w) > 4}
    if own or len(parts) == 1:
        return own
    # Unterpunkt ohne eigenen Namen („N. breakwater, head“): Name der Gruppe (PORTO DI LIDO → lido)
    return {w for w in name_tokens(parts[0].title()) if len(w) > 3}


def _squeeze(s):
    return re.sub(r"([a-z])\1+", r"\1", s)


def word_in(tok, normtext):
    """Ganzes Wort; Doppelkonsonanten zählen einfach (Rochetta = Rocchetta)."""
    if re.search(r"(?<![a-z])" + re.escape(tok) + r"(?![a-z])", normtext):
        return True
    return re.search(r"(?<![a-z])" + re.escape(_squeeze(tok)) + r"(?![a-z])", _squeeze(normtext)) is not None


def light_hit(l, title, body):
    """Steht das Feuer im Abschnitt? Eigener Name: ein Treffer genügt. Nur Gruppenname
    (Unterpunkte wie „PORTO DI LIDO / N. breakwater“): Name muss im Titel, in einer
    Überschrift oder mindestens dreimal im Text stehen (sonst landen alle Lido-Feuer in jedem
    Abschnitt, der Lido nennt)."""
    parts = (l.get("full_name") or l.get("name") or "").split(" / ")
    toks = light_tokens(l)
    if not toks:
        return False
    eigen = {w for w in name_tokens(parts[-1]) if len(w) > 4}
    if eigen:
        btxt = norm(title + " " + body)
        return any(word_in(w, btxt) for w in toks)
    heads = norm(title + " " + " ".join(re.findall(r"^#{2,4} .*$", body, re.M)))
    if any(word_in(w, heads) for w in toks):
        return True
    nb = norm(body)
    return any(len(re.findall(r"\b" + re.escape(w) + r"\b", nb)) >= 3 for w in toks)

