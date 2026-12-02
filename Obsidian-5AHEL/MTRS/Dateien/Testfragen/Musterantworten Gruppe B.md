---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: B
thema: Optische Sensoren · Leistungselektronik · AD/DA-Wandler
punkte: 50
---
# Musterantworten – Gruppe B

**Einleitung des Tests:** Tiroler Getränkehersteller, Abfüllanlage. **Lichtschranke mit Si-Photodiode** zählt Glasflaschen, **Bildsensor** prüft Etiketten und Füllhöhe, **PSD** für Positionen. Sensordaten über **ADW** an die SPS; Förderbandmotor über **Frequenzumrichter** mit Leistungshalbleitern.

## Aufgabe 1 – Multiple Choice (8 P)

| Nr. | Frage | Richtig | Begründung |
|---|---|---|---|
| 1 | Welcher optische Sensor nutzt den äußeren photoelektrischen Effekt? | **c) Photomultiplier** | Licht löst Elektronen aus einer Photokathode im Vakuum (äußerer Effekt); Halbleitersensoren nutzen den inneren Effekt. |
| 2 | Leerlaufspannung eines Si-Photoelements | **b) ca. 0,6 V** | Die Spannung ist durch die Diffusionsspannung des pn-Übergangs begrenzt. |
| 3 | Quantisierungsfehler eines idealen ADW | **b) 0 bis ±½ LSB** | Der Fehler liegt zwischen −½ LSB und +½ LSB (bei Mittelwert-Kennlinie ±½ LSB). |
| 4 | Selbstsperrender N-Kanal-MOSFET (Anreicherungstyp) | **b) Bei $U_{GS} = 0$ V ist kein leitender Kanal vorhanden.** | Erst positive Gate-Source-Spannung erzeugt die Inversionsschicht. |

## Aufgabe 2 – Lückentext: PN-Photodiode (8 P)

> Bei der Herstellung einer PN-Photodiode diffundieren Defektelektronen in den (1) **n-leitenden** Bereich und Leitungselektronen in den (2) **p-leitenden** Bereich. An der Berührungsstelle rekombinieren sie, und es entsteht eine ladungsträgerfreie Zone, die (3) **Sperrschicht**. Die Diffusion ist beendet, wenn sich bei Silizium eine Diffusionsspannung von ca. (4) **0,7 V** aufgebaut hat. Im Betrieb wird die Photodiode in (5) **Sperrrichtung** vorgespannt. Treffen Photonen mit ausreichender Energie auf diese Zone, entstehen (6) **Elektron-Loch-Paare**. Die Defektelektronen wandern zur (7) **p-Zone**, die Elektronen zur n-Zone; im Außenkreis fließt der Photostrom. Diese Betriebsart heißt (8) **photokonduktiver** Betrieb.

> [!tip] Die Falle
> Bei Sperrvorspannung ist es **photokonduktiver** Betrieb (Photoleiterbetrieb). Der **photovoltaische** Betrieb ist die Variante ohne Vorspannung bzw. im 4. Quadranten (Energieabgabe) — der im Test abgegebene Bogen hatte hier den einzigen Fehler.

## Aufgabe 3 – Bildbeschriftung: laterale PSD im PIN-Aufbau (8 P)

| Nr. | Bezeichnung                                           | Erklärung                                        |
| --- | ----------------------------------------------------- | ------------------------------------------------ |
| 1   | **Einfallender Lichtstrahl**                          | erzeugt Ladungsträger im i-Bereich               |
| 2   | **p-Schicht** (p-dotiert)                             | obere, lichtdurchlässige Deckschicht             |
| 3   | **i-Schicht** (intrinsisch)                           | ladungsträgerarme Zone, eigentliche Sensorfläche |
| 4   | **n-Schicht**                                         | untere Schicht, bildet mit p den pn-Übergang     |
| 5   | **Elektrode 1** (seitlicher Kontakt)                  | nimmt Teilstrom $I_1$ ab                         |
| 6   | **Elektrode 2** (seitlicher Kontakt)                  | nimmt Teilstrom $I_2$ ab                         |
| 7   | **Gemeinsame Rückseitenelektrode**                    | gemeinsamer Gegenkontakt                         |
| 8   | **Position des Lichtpunktes** (Abstand von der Mitte) | daraus wird $x$ berechnet                        |

## Aufgabe 4 – Rechenaufgabe (14 P)

### a) 4-Bit-ADW nach sukzessiver Approximation, Bereich 0 … 16 V, $U_{\text{analog}} = 11{,}2$ V (6 P)

| Schritt | Vergleichsspannung $U_{\text{ref}}$ | Ergebnis | Bit |
|---|---|---|---|
| 1 | $8$ V | $11{,}2 > 8$ → **1** | Bit 3 $= 2^3 = 8$ |
| 2 | $8 + 4 = 12$ V | $11{,}2 < 12$ → **0** | Bit 2 $= 2^2 = 4$ |
| 3 | $8 + 2 = 10$ V | $11{,}2 > 10$ → **1** | Bit 1 $= 2^1 = 2$ |
| 4 | $8 + 2 + 1 = 11$ V | $11{,}2 > 11$ → **1** | Bit 0 $= 2^0 = 1$ |

Digitales Ergebnis: $\mathbf{1011_2 = 11_{10}}$

Das entspricht dem Bereich **11 V … 12 V** (die Stufe 11 deckt 11,0 V bis unter 12,0 V ab; Messfehler hier 0,2 V).
> Im abgegebenen Bogen stand „0 – 16 V", was nur den halben Punkt brachte.

### b) Auflösung und LSB-Spannung (2 P)
- Stufen: $2^4 = \mathbf{16}$
- $\text{LSB} = \dfrac{16\ \text{V}}{16} = \mathbf{1\ \text{V}}$

### c) Nötige Bitanzahl für LSB ≤ 5 mV bei 0 … 16 V (3 P)
$$\text{Stufen} = \frac{16\ \text{V}}{5\ \text{mV}} = 3200 \quad\Rightarrow\quad 2^{11} = 2048 < 3200 \le 4096 = 2^{12}$$

Der Wandler braucht mindestens **12 Bit**.

### d) Flash-ADW mit 12 Bit (3 P)
$$n_{\text{Komparatoren}} = 2^{12} - 1 = \mathbf{4095}$$

**Beurteilung:** Nicht sinnvoll. 4095 Komparatoren samt Widerstandskette brauchen enorme Chipfläche, hohe Eingangskapazität und viel Strom; die Genauigkeit leidet unter den vielen Abgleichen. Für 12 Bit setzt man **SAR-Wandler** (ein Komparator, sukzessive Approximation) oder Pipeline-/Sigma-Delta-Wandler ein — Flash nur bis ca. 6–8 Bit.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

**Situation:** Glänzende Glasflaschen berührungslos erfassen; durch die Glasoberfläche entstehen starke **Reflexionen**. Zur Wahl stehen eine **laterale PSD mit Laserstrahl** oder ein **Bildsensor (CCD/CMOS)**. Funktionweise beider Sensoren, Eignung bei Reflexionen, mindestens ein Gegenargument.

**Musterantwort — Bildsensor (CMOS) besser geeignet (Stichworte):**

- **PSD:** ein Lichtfleck → zwei Seitenströme ∝ Abstand zur Mitte; Ausgang = **eine** analoge Position = Summe aller Lichtanteile → Flasche und Spiegelung nicht trennbar.
- **Bildsensor:** Pixelmatrix, Grauwert je Pixel → **ortsaufgelöst** (Form, Lage, Helligkeit); Reflex als heller Streifen erkennbar, maskierbar oder über Pixel mittelbar.
- **Reflexionen:** PSD liefert nur den Intensitätsschwerpunkt → durch Spiegelbilder verfälscht; Bildsensor trennt Reflex von Flasche; 6 m/s → kurze Belichtung + Blitz synchronisierbar.
- **Gegenargument:** Bildsensor **teurer** + Bildverarbeitung/Rechenleistung; PSD billig und schnell → bei grober Position und unkritischem Reflex wirtschaftlicher.
- **Störlicht:** **moduliertes Licht** (gepulste LED/Laser) + **Synchrondemodulation**; Blendenrohr/Sonnenblende; **Schmalbandfilter** passend zur Wellenlänge.

**Fazit:** starke Glasreflexionen + geforderte Zuverlässigkeit → **Bildsensor**; PSD nur bei matten Oberflächen und reiner Positionsaufgabe sinnvoll.

## Quellen (Testfotos)

- [[5aHel - 2026-12-01 14.34.23 (6).jpg]] — Seite 1
- [[5aHel - 2026-12-01 14.34.23 (2).jpg]] — Seite 2
- [[5aHel - 2026-12-01 14.34.23 (7).jpg]] — Seite 3
- [[5aHel - 2026-12-01 14.34.23 (3).jpg]] — Seite 4

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe A]] · [[Musterantworten Gruppe C]] · [[Musterantworten Gruppe D]] · [[Musterantworten Gruppe E]]
