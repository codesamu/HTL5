---
tags:
  - fsst/hackw
---
## 1. Rechtliche Aufbewahrungsfristen (Österreich)
- **Finanzunterlagen: 7 Jahre** (BAO §132 Abs. 3) – verlängert sich, solange ein Verfahren anhängig ist
- **22 Jahre** für Unterlagen mit Grundstücksbezug (UStG §18 Abs. 4 / Grunderwerbsteuer)
- **ABGB §933:** 2 Jahre bei beweglichen, 3 Jahre bei unbeweglichen Sachen
- **Kaufpreisforderung:** bis 30 Jahre
- **Dienstverträge:** bis 30 Jahre (Dienstzeugnis, ABGB §1478)
- **DSGVO:** Verarbeitung nur zur Leistungserbringung; branchenspezifische Fristen laut WKO-Übersicht; **Löschpflichten im Backup-/Archivbereich sind nicht explizit definiert**

## 2. Hardware / Medien
- **Magnetisch:** Festplatten, NAS, SAN/Festplattensubsysteme, USB-HDD, RDX
- **Bandlaufwerke:** lineare Aufzeichnung = DLT, **LTO (Ultrium)**, ADR, SLR; Schrägspuraufzeichnung = DDS, AIT, SAIT
- **Optisch (Kapazitäten!):** CD-R/CD-RW 0,7 GB · DVD 4,7 GB · Blu-ray 25 GB · M-Disc bis 100 GB · WORM 5,2 GB (CD-RW: zwei Laserfrequenzen für Lesen und Schreiben)
- **Magneto-optisch (MO):** 5,25", 9,1 GB – **geschrieben mit Magnetfeld, gelesen mit Laser**

## 3. Sicherungsstrategien
**Vollsicherung (Full):** kompletter Datenstand wird kopiert, in zeitlichen Abständen identisch wiederholt → Sicherungsgenerationen.

**Zuwachssicherung (inkrementell):**
- nur mit Dateisystem-Unterstützung (Archive-Flag „A" pro Datei oder Änderungszeitstempel)
- Ablauf: Sonntag Voll + **A-Flag löschen**; Mo–Sa nur Dateien mit A-Flag sichern, danach **A-Flag wieder löschen**
- **Restore (Crash Donnerstag):** Voll(SO) → MO → DI → MI, **Reihenfolge zwingend**
- Vorteil: wenig Kapazität und Zeit; Nachteil: **Medienverlust/Lesefehler → Datenverlust**, weil alle Generationen nötig sind

**Änderungssicherung (differenziell):**
- gleiche Grundlage, aber **A-Flag wird NICHT gelöscht** → jede Sicherung enthält alles seit der Vollsicherung
- **Restore:** nur Voll(SO) + letzte Sicherung (MI)
- Vorteil: Medienverlust eher tolerierbar; Nachteil: Volumen und Zeit wachsen Richtung Wochenende

**Mehrgenerationensicherung (GFS = Grandfather-Father-Son):**
- täglich = Sohn, wöchentlich = Vater, monatlich = Großvater, dazu Jahresband
- Ausdünnung in Richtung Vergangenheit → Wiederherstellungspunkte nehmen ab
- Beispiel Mo–Sa (Sonntag frei): 5 T + 3 W + 11 M + 1 J = **20 Datenträger/Jahr**
- Beispiel Mo–So: 6 T + 4 W + 11 M + 1 J = **22 Datenträger/Jahr**
- Kombinierbar: täglich inkrementell, wöchentlich/monatlich voll

## 4. Moderne Schutzkonzepte
**Datendeduplizierung:** Analyse am Client (Netzwerkoptimierung) oder Server (Clientlast); feste oder variable Blockgröße; DB über Hashes (Inhalt + Position). Vorteile: hohes Sparpotenzial bei identischen Blöcken, bei Analys e am Client geringe Netzwerklast, hoher Multiplikationsfaktor bei Wiederholungssicherungen. Nachteile: schlecht bei sehr unterschiedlichen Daten (z. B. Video), Performance-/Verwaltungsaufwand, **DB-Problem → Totalverlust der Sicherungsdaten**, SSD als HashDB nötig.

**Immutable Storage:** WORM-Prinzip (Write Once, Read Many) – Daten sind für eine Retention Period unveränderlich, kein Überschreiben/Ändern/Löschen. Gründe: Ransomware-Schutz (auch bei kompromittiertem Admin), Compliance, Schutz vor versehentlichem Löschen.

**S3 Object Storage:** AWS S3, MinIO, Wasabi, Cloudflare; **flache Struktur** statt Verzeichnisbaum, Zugriff über HTTP/REST (PUT/GET); Aufbau: **Buckets** (Container) und **Objects** (Daten + Metadaten + eindeutiger Key).

**S3 Object Lock – zwei Modi:**
- **Governance Mode:** spezielle Admins können die Sperre vorzeitig aufheben → Schutz vor Fehlbedienung
- **Compliance Mode:** niemand (auch kein Root oder Cloud-Support) kann vor Fristablauf löschen → maximaler Schutz

**Air Gap (Luftspalt):** komplette Isolation vom Produktivnetz.
- **physisch:** keine Kabel-/Funkverbindung (Tapes im Tresor, abgesteckte USB-HDD) – sicher, aber manuell und langsamer Restore
- **logisch:** eigene VLANs, strenge Firewall-Regeln, getrennte Konten, ggf. + S3 Object Lock – automatisierbar, schneller Restore

**3-2-1-1-0-Regel (Prüfungsklassiker):**
- **3** Kopien (1 Produktiv + 2 Backups)
- **2** unterschiedliche Medien
- **1** Kopie außer Haus (Offsite)
- **1** Kopie offline (Air Gap) oder unveränderlich (Immutable/Object Lock)
- **0** Fehler bei der regelmäßigen Restore-Prüfung

Zum Lernen würde ich vor allem diese Punkte sicher können: Unterschied inkrementell ↔ differenziell (inkl. Flag-Verhalten und Restore-Reihenfolge), die GFS-Rechenbeispiele, Object-Lock-Modi und die 3-2-1-1-0-Regel.

Wenn du willst, mache ich dir daraus noch einen kompakten einseitigen Lernzettel zum Ausdrucken – sag einfach Bescheid.