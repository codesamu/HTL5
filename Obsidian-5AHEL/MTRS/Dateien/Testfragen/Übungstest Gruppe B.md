---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: B
art: übungstest
punkte: 50
---
# Übungstest – Gruppe B

## Einleitung – Qualitätskontrolle an einer Abfüllanlage

Ein Tiroler Getränkehersteller überwacht seine Abfüllanlage mit optischen Sensoren. Eine **Lichtschranke mit Si-Photodiode** zählt die vorbeifahrenden Glasflaschen, ein **Bildsensor** kontrolliert Etiketten und Füllhöhe. Für eine genaue Positionsbestimmung wird außerdem der Einsatz einer **PSD** geprüft. Alle Sensorsignale werden über **Analog-Digital-Wandler** an die SPS übertragen. Der Förderbandmotor wird über einen Frequenzumrichter mit Leistungshalbleitern betrieben.

## Aufgabe 1 – Multiple Choice (8 P)

*Kreuze jeweils die **eine** richtige Antwort an (je 2 Punkte).*

**1.** Welcher optische Sensor nutzt den äußeren photoelektrischen Effekt?

- [ ] a) PN-Photodiode
- [ ] b) Photowiderstand
- [ ] c) Photomultiplier
- [ ] d) Si-Photoelement

**2.** Wie groß ist die Leerlaufspannung eines Si-Photoelements höchstens?

- [ ] a) ca. 0,06 V
- [ ] b) ca. 0,6 V
- [ ] c) ca. 6 V
- [ ] d) ca. 60 V

**3.** In welchem Bereich liegt der Quantisierungsfehler eines idealen ADW?

- [ ] a) genau 0 LSB
- [ ] b) 0 bis ±½ LSB
- [ ] c) ±1 LSB
- [ ] d) ±2 LSB

**4.** Was gilt für einen selbstsperrenden N-Kanal-MOSFET (Anreicherungstyp)?

- [ ] a) Er leitet bereits bei $U_{GS} = 0$ V.
- [ ] b) Bei $U_{GS} = 0$ V ist kein leitender Kanal vorhanden.
- [ ] c) Er wird über eine pn-Sperrschicht gesteuert.
- [ ] d) Die Majoritätsträger im Kanal sind Löcher.

## Aufgabe 2 – Lückentext: PN-Photodiode (8 P)

*Ergänze die Lücken mit den passenden Begriffen aus dem Wortspeicher. Nicht alle Begriffe werden benötigt (je 1 Punkt).*

> **Wortspeicher:** n-leitenden · p-leitenden · Sperrschicht · Driftzone · 0,7 V · 7 V · Sperrrichtung · Durchlassrichtung · Elektron-Loch-Paare · Photonen · p-Zone · photokonduktiver · photovoltaischer

Bei der Herstellung einer PN-Photodiode diffundieren Defektelektronen in den (1) __________ Bereich und Leitungselektronen in den (2) __________ Bereich. An der Berührungsstelle rekombinieren sie, und es entsteht eine ladungsträgerfreie Zone, die (3) __________. Die Diffusion ist beendet, wenn sich bei Silizium eine Diffusionsspannung von ca. (4) __________ aufgebaut hat. Im Betrieb wird die Photodiode in (5) __________ vorgespannt. Treffen Photonen mit ausreichender Energie auf diese Zone, entstehen (6) __________. Die Defektelektronen wandern zur (7) __________, die Elektronen zur n-Zone; im Außenkreis fließt der Photostrom. Diese Betriebsart heißt (8) __________ Betrieb.

## Aufgabe 3 – Bildbeschriftung: laterale PSD im PIN-Aufbau (8 P)

*Das Bild zeigt den Schnitt durch eine eindimensionale Lateral-effekt-PSD (PIN-Aufbau). Benenne die nummerierten Elemente (je 1 Punkt).*

> [!warning] Achtung
> Der Originalbogen ist ausgefüllt fotografiert. Die **Abbildung** selbst ist unbeschriftet — die Lösungen stehen erst in der Tabelle darunter, also beim Üben einfach weglassen.

![[5aHel - 2026-12-01 14.34.23 (2).jpg]]

| Nr. | Bezeichnung | Nr. | Bezeichnung |
|---|---|---|---|
| 1 |  | 5 |  |
| 2 |  | 6 |  |
| 3 |  | 7 |  |
| 4 |  | 8 |  |

## Aufgabe 4 – Rechenaufgabe (14 P)

**a) 4-Bit-ADW nach sukzessiver Approximation (6 P)**
Eingangsbereich 0 … 16 V, am Eingang liegt $U_{\text{analog}} = 11{,}2$ V. Trage für jeden Schritt die Vergleichsspannung, das Vergleichsergebnis (< oder >) und das gesetzte Bit in die Tabelle ein und gib das digitale Ergebnis sowie den zugehörigen Bereich an.

| Schritt | Vergleichsspannung $U_{\text{ref}}$ | Ergebnis (< oder >) | Bit     |
| ------- | ----------------------------------- | ------------------- | ------- |
| 1       |                                     |                     | Bit 3 = |
| 2       |                                     |                     | Bit 2 = |
| 3       |                                     |                     | Bit 1 = |
| 4       |                                     |                     | Bit 0 = |

Digitales Ergebnis: __________ entspricht dem Bereich: __________

**b) Auflösung und LSB-Spannung (2 P)**
Wie groß sind die Auflösung (Anzahl der Stufen) und die LSB-Spannung dieses 4-Bit-Wandlers?

**c) Nötige Bitanzahl (3 P)**
Die Füllhöhenmessung verlangt im gleichen Bereich (0 … 16 V) eine LSB-Spannung von höchstens 5 mV. Wie viele Bit muss der Wandler mindestens haben? Rechnung angeben.

**d) Flash-ADW (3 P)**
Wie viele Komparatoren bräuchte ein Flash-ADW mit der in c) ermittelten Bitanzahl? Beurteile kurz, ob diese Lösung sinnvoll ist.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

Die Position der glänzenden Glasflaschen soll berührungslos erfasst werden. Durch die Glasoberfläche entstehen starke **Reflexionen**. Zur Auswahl stehen eine **Lateral-effekt-PSD mit Laserstrahl** oder ein **Bildsensor (CCD- oder CMOS-Zeilenkamera)**.

Entscheide begründet, welches System eingesetzt werden soll. Gehe dabei auf die Funktionsweise beider Sensoren, ihre Eignung bei Reflexionen und auf mindestens **ein Gegenargument** (Kosten, Aufwand, Geschwindigkeit) ein. Nenne zusätzlich **eine Maßnahme**, um Störungen durch Fremdlicht zu verringern.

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
- [[Musterantworten Gruppe B]] — Lösungen zu diesem Bogen
- [[Übungstest Gruppe A]] · [[Übungstest Gruppe C]] · [[Übungstest Gruppe D]] · [[Übungstest Gruppe E]]
