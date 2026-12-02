---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: E
art: übungstest
punkte: 50
---
# Übungstest – Gruppe E

## Einleitung – Wechselrichter eines E-Busses

Ein Tiroler Verkehrsverbund setzt **Elektrobusse** ein. Ihr Antriebswechselrichter (Batteriespannung ca. **800 V**) ist aus **IGBT-Halbbrückenmodulen** aufgebaut. Die Phasenströme werden über **Shunt-Widerstände** gemessen und von **Analog-Digital-Wandlern** digitalisiert.

An der Ladestation im Busdepot erkennt eine **CMOS-Kamera** das Kennzeichen des Busses, und ein Lichtsensor schaltet die Platzbeleuchtung. Die folgenden Aufgaben beziehen sich auf dieses System.

## Aufgabe 1 – Multiple Choice (8 P)

*Kreuze jeweils die **eine** richtige Antwort an (je 2 Punkte).*

**1.** Welche Aussage über den Photomultiplier ist richtig?

- [ ] a) Mit einem Verstärkungsfaktor bis ca. $10^8$ können einzelne Photonen nachgewiesen werden.
- [ ] b) Er nutzt den Sperrschicht-Photoeffekt.
- [ ] c) Er ist ein Halbleiterbauelement ohne Vakuum.
- [ ] d) Seine Grenzfrequenz liegt bei ca. 1 kHz.

**2.** Bei welchem Bauelement kann durch einen parasitären NPN-Transistor der Latch-Up-Effekt auftreten?

- [ ] a) JFET
- [ ] b) IGBT
- [ ] c) DIAC
- [ ] d) PN-Photodiode

**3.** Welche Aussage beschreibt den Sigma-Delta-ADW?

- [ ] a) Er besteht aus einer Reihe von $2^n - 1$ Komparatoren.
- [ ] b) Er arbeitet mit Oversampling, einem 1-Bit-ADW und digitaler Filterung.
- [ ] c) Er vergleicht die Eingangsspannung mit einem Sägezahn und stoppt einen Zähler.
- [ ] d) Er besteht aus einem R-2R-Widerstandsnetzwerk.

**4.** Was versteht man unter der Kriechstrecke?

- [ ] a) den kürzesten Abstand zwischen zwei Potentialen durch die Luft
- [ ] b) den kürzesten Pfad entlang der Isolierstoffoberfläche
- [ ] c) die Länge der Bonddrähte im Modul
- [ ] d) die Dicke des DBC-Substrats

## Aufgabe 2 – Lückentext: IGBT (8 P)

*Ergänze die Lücken mit den passenden Begriffen aus dem Wortspeicher. Nicht alle Begriffe werden benötigt (je 1 Punkt).*

> **Wortspeicher:** MOSFET · Bipolartransistors · Gate · Kollektor · Defektelektronen · Photonen · n⁻-Driftzone · p-Wanne · NPN · Thyristorstruktur · Diodenstruktur · Latch-Up · Blooming

Der IGBT kombiniert die spannungsgesteuerte Ansteuerung eines (1) __________ mit der hohen Stromtragfähigkeit eines (2) __________. Er wird über das isolierte (3) __________ nahezu leistungslos angesteuert. Im Durchlassfall injiziert das p⁺-Substrat (4) __________ in die schwach dotierte (5) __________, wodurch der Durchlasswiderstand stark sinkt. Durch den Schichtaufbau entsteht ein parasitärer (6) __________-Transistor, der zusammen mit dem PNP-Transistor eine Vierschicht-(7) __________ bildet. Zu hohe Ströme können den (8) __________-Effekt auslösen, bei dem der IGBT nicht mehr abschaltbar ist.

## Aufgabe 3 – Bildbeschriftung: thermischer Aufbau eines IGBT-Moduls (8 P)

*Das Bild zeigt den thermischen Aufbau eines IGBT-Leistungsmoduls (Schnittbild, nicht maßstäblich). Benenne die nummerierten Elemente (je 1 Punkt).*

![[5aHel - 2026-12-01 14.34.23 (14).jpg]]

| Nr. | Bezeichnung | Nr. | Bezeichnung |
|---|---|---|---|
| 1 |  | 5 |  |
| 2 |  | 6 |  |
| 3 |  | 7 |  |
| 4 |  | 8 |  |

## Aufgabe 4 – Rechenaufgabe (14 P)

**a) 4-Bit-ADW nach sukzessiver Approximation (6 P)**
Eingangsbereich 0 … 8 V, am Eingang liegt $U_{\text{analog}} = 2{,}7$ V. Trage für jeden Schritt die Vergleichsspannung, das Vergleichsergebnis (< oder >) und das gesetzte Bit in die Tabelle ein und gib das digitale Ergebnis sowie den zugehörigen Bereich an.

| Schritt | Vergleichsspannung $U_{\text{ref}}$ | Ergebnis (< oder >) | Bit     |
| ------- | ----------------------------------- | ------------------- | ------- |
| 1       |                                     |                     | Bit 3 = |
| 2       |                                     |                     | Bit 2 = |
| 3       |                                     |                     | Bit 1 = |
| 4       |                                     |                     | Bit 0 = |

Digitales Ergebnis: __________ entspricht dem Bereich: __________

**b) 8-Bit-Flash-ADW (2 P)**
Wie viele Komparatoren bräuchte ein 8-Bit-Flash-ADW? Nenne einen Vorteil dieses Wandlertyps.

**c) Shunt-Messung (4 P)**
Ein Phasenstrom von bis zu 400 A fließt durch einen Shunt mit $R_{\text{Sh}} = 1\ \text{m}\Omega$. Die Shuntspannung wird 10-fach verstärkt und von einem 12-Bit-ADW (0 … 4,096 V) gewandelt. Berechne die maximale Shuntspannung, die maximale ADW-Eingangsspannung, die LSB-Spannung und die kleinste auflösbare Stromänderung.

**d) Abtastrate (2 P)**
Der Phasenstrom enthält Frequenzanteile bis 10 kHz. Welche Abtastrate muss der ADW mindestens haben?

## Aufgabe 5 – Offene Begründungsfrage (12 P)

Im Testlauf des neuen E-Bus-Wechselrichters treten zwei Probleme auf: Die IGBT-Chips **überhitzen** bei Bergfahrten mit hoher Last, und bei feuchter, verschmutzter Umgebung (Streusalz im Winter) kommt es zu **Isolationsfehlern** zwischen den Anschlüssen des Moduls.

Analysiere mögliche Ursachen für **beide** Probleme anhand des Modulaufbaus. Schlage für jedes Problem mindestens **zwei** begründete Verbesserungen vor.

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
- [[Musterantworten Gruppe E]] — Lösungen zu diesem Bogen
- [[Übungstest Gruppe A]] · [[Übungstest Gruppe B]] · [[Übungstest Gruppe C]] · [[Übungstest Gruppe D]]
