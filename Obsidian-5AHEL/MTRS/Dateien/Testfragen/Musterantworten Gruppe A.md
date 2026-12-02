---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: A
thema: Optische Sensoren · Leistungselektronik · AD/DA-Wandler
punkte: 50
---
# Musterantworten – Gruppe A

**Einleitung des Tests:** CNC-Werkzeugmaschine mit Laser-Ausrichtungssystem, Referenz-Laserstrahl auf eine **PSD**, Photoströme über **ADW** digitalisiert; Spindelmotor über **Frequenzumrichter** mit **IGBT**-Halbbrückenmodulen.
Rechenwege vollständig, Ergebnisse mit Einheit — Folgefehler werden berücksichtigt.

## Aufgabe 1 – Multiple Choice (8 P)

| Nr. | Frage | Richtig | Begründung |
|---|---|---|---|
| 1 | Welcher Sensoreffekt wird bei einer Si-Photodiode genutzt? | **b) Sperrschicht-Photoeffekt** | Photonen erzeugen im pn-Übergang Elektron-Loch-Paare; die Sperrschicht trennt die Ladungen. |
| 2 | Aussage über eine Lateral-effekt-PSD | **b) Treffen zwei Lichtpunkte auf, gibt sie deren Schwerpunkt aus.** | Die PSD ist ein analoger Positionssensor; sie liefert die Stromverteilung, nicht einzelne Punkte. |
| 3 | Komparatoren eines 6-Bit-Flash-ADW | **c) 63** | $2^n - 1 = 2^6 - 1 = 63$ |
| 4 | Anschlussbezeichnungen eines IGBT | **b) Gate, Kollektor, Emitter** | Gate ist spannungsgesteuert isoliert; Kollektor/Emitter sind die Lastanschlüsse. |

## Aufgabe 2 – Lückentext: CCD-Sensor (8 P)

> Ein CCD-Sensor ist eine Kette von (1) **Kondensatoren**, bei der die Ladungsverschiebung durch mindestens zwei überlappende (2) **Taktsignale** gesteuert wird. Wird ein Pixel überbelichtet, kann Ladung in benachbarte Pixel überlaufen; diesen Effekt nennt man (3) **Blooming**. Bei (4) **CMOS**-Sensoren tritt dieser Effekt praktisch nicht mehr auf. Dort lassen sich außerdem Funktionen wie Belichtungskontrolle oder die (5) **Analog-Digital-Wandlung** direkt im Sensorchip integrieren. CCD-Sensoren liefern normalerweise nur (6) **Grauwerte**. Für Farbbilder werden in teureren Videokameras (7) **Prismenblöcke** eingesetzt, die das Licht auf (8) **drei** CCD-Chips aufteilen.

## Aufgabe 3 – Bildbeschriftung: vertikaler IGBT-Aufbau (8 P)

| Nr. | Bezeichnung | Erklärung |
|---|---|---|
| 1 | **Emitter** (Emitter-Metallisierung) | Anschluss der n⁺-Source-Zone |
| 2 | **Gate** (Gateelektrode, poly-Si) | isolierte Steuerelektrode |
| 3 | **Oxidschicht / Gateoxid** (Isolierschicht) | trennt Gate vom Halbleiter (MOS-Struktur) |
| 4 | **n-Kanal** (n⁺-Source-Zone) | Kanalbereich unter dem Gate |
| 5 | **p-Wanne** (p-Basis) | bildet mit der n-Driftzone den pn-Übergang |
| 6 | **n-Driftzone** (n⁻-Basis) | nimmt die Sperrspannung auf |
| 7 | **p-Substrat** (p⁺-Kollektorzone) | injiziert Ladungsträger in die Driftzone |
| 8 | **Kollektor** (Kollektor-Metallisierung) | Lastanschluss auf der Rückseite |

## Aufgabe 4 – Rechenaufgabe (14 P)

### a) PSD-Position (4 P)
Gegeben: $L = 10\ \text{mm}$, $I_1 = 30\ \mu\text{A}$ (Elektrode 1), $I_2 = 50\ \mu\text{A}$ (Elektrode 2).

$$x = \frac{L}{2} \cdot \frac{I_2 - I_1}{I_1 + I_2} = \frac{10\ \text{mm}}{2} \cdot \frac{50 - 30}{30 + 50} = 5\ \text{mm} \cdot \frac{20}{80} = \mathbf{1{,}25\ \text{mm}}$$

Der Lichtpunkt liegt **1,25 mm von der Sensormitte entfernt, zur Elektrode 2 hin** (positives Vorzeichen).

### b) 12-Bit-ADW, Bereich 0 … 5 V (4 P)
- Auflösung: $2^{12} = \mathbf{4096}$ Stufen
- LSB-Spannung: $\Delta U = \dfrac{U_{\text{ref}}}{2^n} = \dfrac{5\ \text{V}}{4096} = \mathbf{1{,}22\ \text{mV}}$
- maximaler Quantisierungsfehler: $\pm \tfrac{1}{2}\,\text{LSB} = \mathbf{\pm 0{,}61\ \text{mV}}$

### c) Digitalwert bei $U_E = 3{,}30\ \text{V}$ (4 P)
$$D = \frac{U_E}{U_{\text{ref}}} \cdot 2^n = \frac{3{,}30}{5} \cdot 4096 = 2703{,}36 \;\Rightarrow\; \mathbf{2703_{10}}$$

Hexadezimal: $2703_{10} = \mathbf{A8F_{16}}$

> Hinweis: Wer mit $2^n - 1 = 4095$ rechnet, erhält $2702{,}7$ und damit ebenfalls $2703$; bei einfachem Abschneiden (truncate) entsteht $2702 = A8E_{16}$. Beide Ergebnisse wurden in der Korrektur akzeptiert.

### d) Abtastrate (2 P)
$$f_A \ge 2 \cdot f_{\max} = 2 \cdot 2\ \text{kHz} = \mathbf{4\ \text{kHz}}$$

Grundlage ist das **Nyquist-Shannon-Abtasttheorem**: Die Abtastfrequenz muss mehr als doppelt so groß sein wie die höchste im Signal enthaltene Frequenz, sonst entsteht **Aliasing**.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

**Situation:** Frequenzumrichter am 400-V-Drehstromnetz, Zwischenkreisspannung ca. 560 V, Leistung 30 kW, Schaltfrequenz 8 kHz. Ein Kollege schlägt Leistungs-MOSFETs vor, „weil diese schneller schalten“.

**Musterantwort — IGBT besser geeignet (Stichworte):**

- **Spannung:** 560 V Zwischenkreis → 900 V minimum, üblich **1200-V-IGBT**; IGBT 600 V … 6,5 kV, MOSFET über 600–900 V nur mit hohem $R_{DS(on)}$.
- **Strom/Verluste:** 30 kW → ca. 40–50 A; MOSFET-$R_{DS(on)}$ steigt ~quadratisch mit $U_{DS}$ → $I^2R$ dominiert; IGBT $U_{CE,sat} \approx 1{,}7$–$2{,}5$ V → weniger Leitverluste.
- **Frequenz:** 8 kHz liegt im IGBT-Bereich (bis ~20 kHz) → MOSFET-Tempo bringt kaum Vorteil; Schaltverluste bei 560 V/hohen Strömen wieder hoch; beide spannungsgesteuert, Gatewiderstand + **Totzeit** nötig.
- **Aufbau:** DCB-Keramik (Al₂O₃/AlN), dünne Wärmeleitpaste/-folie, großer Kühlkörper; integrierte Freilaufdiode; niederinduktive, symmetrische Anschlüsse; **NTC** zur Übertemperaturabschaltung.

**Fazit:** hohe Spannung + hohe Ströme bei nur 8 kHz → **IGBT** wirtschaftlicher und thermisch beherrschbar; MOSFET nur bei kleiner Spannung und hoher Frequenz im Vorteil.

## Quellen (Testfotos)

- [[5aHel - 2026-12-01 14.34.23.jpg]] — Seite 1
- [[5aHel - 2026-12-01 14.34.23 (9).jpg]] — Seite 2
- [[5aHel - 2026-12-01 14.34.23 (10).jpg]] — Seite 3
- [[5aHel - 2026-12-01 14.34.23 (11).jpg]] — Seite 4

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe B]] · [[Musterantworten Gruppe C]] · [[Musterantworten Gruppe D]] · [[Musterantworten Gruppe E]]
