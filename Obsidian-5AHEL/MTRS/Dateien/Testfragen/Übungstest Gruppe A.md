---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: A
art: übungstest
punkte: 50
---
# Übungstest – Gruppe A

## Einleitung – CNC-Werkzeugmaschine

In einer CNC-Werkzeugmaschine richtet ein Laser-Ausrichtungssystem das Werkstück aus; ein Referenz-Laserstrahl trifft dabei auf eine **PSD**. Die entstehenden Photoströme werden über **ADW** digitalisiert. Der Spindelmotor wird von einem **Frequenzumrichter** mit **IGBT-Halbbrückenmodulen** angetrieben. Die folgenden Aufgaben beziehen sich auf diese Anlage.

## Aufgabe 1 – Multiple Choice (8 P)

*Kreuze jeweils die **eine** richtige Antwort an (je 2 Punkte).*

> [!warning] Hinweis zur Quelle
> Seite 1 des Originalbogens lag nicht als Foto vor. Fragen und Optionen sind aus den Musterantworten rekonstruiert — Inhalt und richtige Antwort stimmen, der Wortlaut der Ablenker kann leicht abweichen.

**1.** Welcher Sensoreffekt wird bei einer Si-Photodiode genutzt?

- [ ] a) äußerer photoelektrischer Effekt
- [ ] b) Sperrschicht-Photoeffekt
- [ ] c) Photoleitung in einem sperrschichtfreien Halbleiter
- [ ] d) Sekundärelektronenvervielfachung

**2.** Welche Aussage über eine Lateral-effekt-PSD ist richtig?

- [ ] a) Sie gibt die Position jedes einzelnen Lichtpunkts getrennt aus.
- [ ] b) Treffen zwei Lichtpunkte auf, gibt sie deren Schwerpunkt aus.
- [ ] c) Sie liefert ein zweidimensionales Grauwertbild.
- [ ] d) Sie arbeitet nur mit gepulstem Licht.

**3.** Wie viele Komparatoren benötigt ein 6-Bit-Flash-ADW?

- [ ] a) 6
- [ ] b) 32
- [ ] c) 63
- [ ] d) 64

**4.** Wie heißen die drei Anschlüsse eines IGBT?

- [ ] a) Basis, Kollektor, Emitter
- [ ] b) Gate, Kollektor, Emitter
- [ ] c) Gate, Drain, Source
- [ ] d) Anode, Kathode, Gate

## Aufgabe 2 – Lückentext: CCD-Sensor (8 P)

*Ergänze die Lücken (je 1 Punkt).*

Ein CCD-Sensor ist eine Kette von (1) __________, bei der die Ladungsverschiebung durch mindestens zwei überlappende (2) __________ gesteuert wird. Wird ein Pixel überbelichtet, kann Ladung in benachbarte Pixel überlaufen; diesen Effekt nennt man (3) __________. Bei (4) __________-Sensoren tritt dieser Effekt praktisch nicht mehr auf. Dort lassen sich außerdem Funktionen wie Belichtungskontrolle oder die (5) __________ direkt im Sensorchip integrieren. CCD-Sensoren liefern normalerweise nur (6) __________. Für Farbbilder werden in teureren Videokameras (7) __________ eingesetzt, die das Licht auf (8) __________ CCD-Chips aufteilen.

## Aufgabe 3 – Bildbeschriftung: vertikaler IGBT-Aufbau (8 P)

*Das Bild zeigt den Schnitt durch einen IGBT. Benenne die nummerierten Elemente (je 1 Punkt).*

![[5aHel - 2026-12-01 14.34.23 (9).jpg]]

| Nr. | Bezeichnung | Nr. | Bezeichnung |
|---|---|---|---|
| 1 |  | 5 |  |
| 2 |  | 6 |  |
| 3 |  | 7 |  |
| 4 |  | 8 |  |

## Aufgabe 4 – Rechenaufgabe (14 P)

**a) PSD-Position (4 P)**
Eine PSD hat die wirksame Länge $L = 10\ \text{mm}$. Bei Beleuchtung fließen an den beiden Elektroden die Ströme $I_1 = 30\ \mu\text{A}$ und $I_2 = 50\ \mu\text{A}$. Berechne die Position $x$ des Lichtflecks. Formel: $x = \dfrac{L}{2} \cdot \dfrac{I_2 - I_1}{I_1 + I_2}$

**b) 12-Bit-ADW, Bereich 0 … 5 V (4 P)**
Berechne die Anzahl der Stufen, die LSB-Spannung und den maximalen Quantisierungsfehler.

**c) Digitalwert bei $U_E = 3{,}30\ \text{V}$ (4 P)**
Gib den Digitalwert dezimal und hexadezimal an (der Wandler rundet ab).

**d) Abtastrate (2 P)**
Das Signal enthält Frequenzanteile bis 2 kHz. Welche Abtastrate ist mindestens nötig? Begründe.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

Der Spindelantrieb der CNC-Maschine wird von einem Frequenzumrichter am 400-V-Drehstromnetz gespeist (Zwischenkreisspannung ca. 560 V, Leistung 30 kW, Schaltfrequenz 8 kHz). Ein Kollege schlägt **Leistungs-MOSFETs** vor, „weil diese schneller schalten".

Beurteile diesen Vorschlag. Vergleiche dazu **IGBT und MOSFET** hinsichtlich Sperrspannung, Durchlassverlusten und Schaltfrequenz und triff eine begründete Entscheidung. Nenne zusätzlich **eine konstruktive Maßnahme**, um die Verlustwärme im Modulaufbau abzuführen.

## Punkte & Note

| Aufgabe | 1 MC | 2 Lückentext | 3 Bild | 4 Rechnen | 5 Offen | Σ |
|---|---|---|---|---|---|---|
| max | 8 | 8 | 8 | 14 | 12 | **50** |
| erreicht |  |  |  |  |  |  |

| Note | Bezeichnung | Prozent | Punkte |
|---|---|---|---|
| 1 | Sehr gut | 88 – 100 % | 44 – 50 |
| 2 | Gut | 75 – 87 % | 37,5 – 43,5 |
| 3 | Befriedigend | 62 – 74 % | 31 – 37 |
| 4 | Genügend | 50 – 61 % | 25 – 30,5 |
| 5 | Nicht genügend | 0 – 49 % | 0 – 24,5 |

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe A]] — Lösungen zu diesem Bogen
- [[Übungstest Gruppe B]] · [[Übungstest Gruppe C]] · [[Übungstest Gruppe D]] · [[Übungstest Gruppe E]]
