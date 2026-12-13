#!/usr/bin/env python3
"""Selbsttest der Schrittbestimmung ohne Netz: python3 site/automatisierung/test_automatik.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import automatik as a  # noqa: E402

INITIAL = """**Stand:** x · Buchbranch `buch/revier-test` · Serie T, Band 2

**Zusammenfassung:** 2 von 4 Abschnitten abgeschlossen. Initialisiert.

### Initialisierung
- [x] Initialisierungs-PR nach Regel anlegen:

### Abschnitte
- [x] 2 Abschnitte abgeschlossen (#1): 1.1, 1.2
- [ ] 2.1 Hafen – b-001 Tiefe (blockierend)
- [ ] 2.2 Bucht – kein Einzelbefund, Durchsicht und Abschluss offen

### Nachlauf
- [ ] Punkt A lesen
- [ ] Punkt B lesen (Automatik: zurückgestellt, 13.12.2026, Host gesperrt)
"""

NACHARBEIT = """### Abschnitte

#### Kapitel 1
- 1.1 Überblick
  - [x] Strukturlektorat bestanden
  - [ ] Sprachlektorat bestanden
  - [ ] Schlusskorrektur bestanden
- 1.2 Ort
  - [ ] Strukturlektorat bestanden (mit Ausführlichkeit)
  - [ ] Sprachlektorat bestanden
  - [ ] Schlusskorrektur bestanden
#### Kapitel 2
- 2.1 Hafen
  - [ ] Strukturlektorat bestanden (mit Ausführlichkeit)
  - [ ] Sprachlektorat bestanden
  - [ ] Schlusskorrektur bestanden
"""


def c(body, t='2026-12-13T10:00:00Z', login='x'):
    return {'body': body, 'created_at': t, 'user': {'login': login}}


class Test(unittest.TestCase):
    def setUp(self):
        self.ini = a.initial_info({'number': 2, 'title': 'INITIAL T Band 2 – Test', 'body': INITIAL, 'state': 'open'})
        self.na = a.nacharbeit_info({'number': 9, 'body': NACHARBEIT, 'state': 'open'})

    def test_initial(self):
        self.assertTrue(self.ini['init'])
        self.assertEqual(self.ini['branch'], 'buch/revier-test')
        self.assertEqual(self.ini['fertig'], {'1.1', '1.2'})
        self.assertEqual(self.ini['blockiert'], {'2.1'})
        self.assertEqual(len(self.ini['nachlauf_auto']), 1)

    def test_lektorat_frueheste_pruefart_im_kapitel(self):
        la = a.lektorat_auftrag(self.ini, self.na)
        self.assertEqual((la['kapitel'], la['art'], la['abschnitte']), (1, 'struktur', ['1.2']))

    def test_reihenfolge_stufen(self):
        stufe, d = a.band_schritt({}, self.ini, self.na, [], [])
        self.assertEqual(stufe, 'lektorat')
        mk = a.marken([c('LEKTORAT-FERTIG: lektorat-9-kap-01-struktur | struktur | 3 Befunde | editorial/x.md')])
        stufe, d = a.band_schritt({}, self.ini, self.na, mk, [])
        self.assertEqual(stufe, 'korrektur')
        mk += a.marken([c('KORREKTUR-FERTIG: korrektur-9-kap-01-struktur | 3 behoben | PR #5', '2026-12-13T11:00:00Z')])
        self.assertEqual(a.band_schritt({}, self.ini, self.na, mk, [])[0], 'lektorat')

    def test_eigener_claim_wird_fortgesetzt_fremder_blockiert(self):
        mk = a.marken([c('`NACHLAUF-CLAIM: nachlauf-2 | openhands | 2026-12-13T10:00Z`')])
        self.assertEqual(a.band_schritt({}, self.ini, self.na, mk, [])[0], 'fortsetzen')
        jetzt = a.jetzt().strftime('%Y-%m-%dT%H:%M:%SZ')
        mk = a.marken([c('NACHLAUF-CLAIM: nachlauf-2 | claude | x', jetzt)])
        stufe, grund = a.band_schritt({}, self.ini, self.na, mk, [])
        self.assertIsNone(stufe)
        self.assertIn('claude', grund)

    def test_sperre_nach_zwei_fehlern(self):
        mk = a.marken([c('AUTO-FEHLER: band-2 | lektorat | x'), c('AUTO-FEHLER: band-2 | lektorat | y')])
        self.assertIsNone(a.band_schritt({}, self.ini, self.na, mk, [])[0])
        mk += a.marken([c('AUTO-FERTIG: band-2 | entsperrt', '2026-12-14T00:00:00Z')])
        self.assertIsNotNone(a.band_schritt({}, self.ini, self.na, mk, [])[0])

    def test_offener_automatik_pr_wird_zuerst_gemergt(self):
        pr = {'number': 7, 'base': {'ref': 'buch/revier-test'}, 'head': {'ref': 'ghostwriter/auto/revier-test/x'}}
        self.assertEqual(a.band_schritt({}, self.ini, self.na, [], [pr])[0], 'mergen')

    def test_nicht_initialisiert(self):
        body = INITIAL.replace('- [x] Initialisierungs-PR', '- [ ] Initialisierungs-PR')
        ini = a.initial_info({'number': 2, 'title': 'INITIAL T Band 2 – Test', 'body': body, 'state': 'open'})
        self.assertEqual(a.band_schritt({}, ini, None, [], [])[0], 'vorbereitung')
        mk = a.marken([c('INIT-VOR-FERTIG: initial-2 | gegliedert | #2')])
        self.assertEqual(a.band_schritt({}, ini, None, mk, [])[0], 'initialisierung')


if __name__ == '__main__':
    unittest.main()
