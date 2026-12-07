# Fehlende Domainfreigaben – Balearen Band 1

Am 7. Dezember 2026 gegen aktuelle effektive Richtlinie geprüft: observations_current=true, network_policy.state=enforced, 398 konfigurierte Hosteinträge. Alle sieben folgenden Hosts fehlen; tatsächliche Abrufe liefern Tunnel403. Keine Netzwerkänderung vorgenommen.

| Host | Abschnitt | Zweck |
|---|---|---|
| `www.salvamentomaritimo.es` | 4.4/4.5 | Aktuelle SAR-Zentren, Notruf- und Funkbetriebsdaten |
| `sede.agenciatributaria.gob.es` | 5.3 | Aktuelle Zollanwendung und vorübergehende Verwendung von Yachten |
| `fondeos.caib.es` | 6.1 | Im bisherigen Band genannte Ankerhilfe; heutigen Zugang ermitteln |
| `atlasposidonia.com` | 6.1 | Von CAIB verlinkter Posidonia-Atlas |
| `reservas.portsib.es` | 5.4/6.2 | Von CAIB per HTTP302 verlinkte Buchung regulierter Bojen |
| `intranet.caib.es` | 6.3 | Von CAIB verlinktes Cabrera-Antrags-/Reservierungssystem |
| `reservacabrera.caib.es` | 6.3 | Zusätzlicher amtlich genannter Cabrera-Buchungshost |

Zugriffsqueue: #1076 und Redaktionsqueue #556. armada.defensa.gob.es und home-affairs.ec.europa.eu sind bereits erfasst; keine Dubletten. EUR-Lex ist erlaubt, liefert aber HTTP202 leer. CAIB-Charterpfade404/500, IHM-Katalog503 und IDEIB-Viewerhülle sind getrennte Inhalts-/Pfadprobleme.
