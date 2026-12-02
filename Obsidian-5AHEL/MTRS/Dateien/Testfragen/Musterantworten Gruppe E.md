---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: E
thema: Optische Sensoren · Leistungselektronik · AD/DA-Wandler
punkte: 50
---
# Musterantworten – Gruppe E

**Einleitung des Tests:** E-Bus eines Tiroler Verkehrsverbunds. Der Antriebswechselrichter (Batteriespannung ca. **800 V**) ist aus **IGBT-Halbbrückenmodulen** aufgebaut; die Phasenströme werden über **Shunt-Widerstände** gemessen und mit **ADW** digitalisiert. An der Ladestation erkennt eine **CMOS-Kamera** das Kennzeichen, ein Lichtsensor schaltet die Platzbeleuchtung.
Dieser Bogen war **unbearbeitet** — hier die vollständigen Musterantworten.

## Aufgabe 1 – Multiple Choice (8 P)

| Nr. | Frage | Richtig | Begründung |
|---|---|---|---|
| 1 | Aussage über den Photomultiplier | **a) Mit einem Verstärkungsfaktor bis ca. $10^8$ können einzelne Photonen nachgewiesen werden.** | Sekundärelektronenvervielfacher im Vakuum; deshalb Einzelphotonen-Nachweis. |
| 2 | Bauteil mit Latch-Up durch parasitären NPN-Transistor | **b) IGBT** | Vierschichtstruktur (pnpn) → parasitärer Thyristor, der bei Überstrom zündet. |
| 3 | Sigma-Delta-ADW | **b) Er arbeitet mit Oversampling, einem 1-Bit-ADW und digitaler Filterung.** | Grobe 1-Bit-Wandlung mit hoher Rate, Rauschen wird geformt und digital gefiltert. |
| 4 | Kriechstrecke | **b) der kürzeste Pfad entlang der Isolierstoffoberfläche** | Luftstrecke = durch die Luft, Kriechstrecke = über die Oberfläche. |

## Aufgabe 2 – Lückentext: IGBT (8 P)

> Der IGBT kombiniert die spannungsgesteuerte Ansteuerung eines (1) **Bipolartransistor** mit der hohen Stromtragfähigkeit eines (2) **MOSFET**. Er wird über das isolierte (3) **Gate** nahezu leistungslos angesteuert. Im Durchlassfall injiziert das p⁺-Substrat (4) **Defektelektronen** in die schwach dotierte (5) **n⁻-Driftzone**, wodurch der Durchlasswiderstand stark sinkt (Leitfähigkeitsmodulation). Durch den Schichtaufbau entsteht ein parasitärer (6) **NPN**-Transistor, der zusammen mit dem PNP-Transistor eine Vierschicht-(7) **Thyristorstruktur** bildet. Zu hohe Ströme können den (8) **Latch-Up**-Effekt auslösen, bei dem der IGBT nicht mehr abschaltbar ist.

## Aufgabe 3 – Bildbeschriftung: thermischer Aufbau eines IGBT-Moduls (8 P)

| Nr. | Bezeichnung                                  | Erklärung                                |
| --- | -------------------------------------------- | ---------------------------------------- |
| 1   | **Bonddraht** (Aluminium-Dickdraht)          | verbindet Chip und Leiterbahn            |
| 2   | **Halbleiterchip** (IGBT-/Diodenchip)        | eigentliches Leistungsbauelement         |
| 3   | **Obere Kupferschicht** (Leiterbahn des DCB) | Stromführung, Wärmespreizung             |
| 4   | **Keramikisolierung** (Al₂O₃ bzw. AlN)       | elektrische Isolation, gute Wärmeleitung |
| 5   | **Untere Kupferschicht** des DCB             | Wärmespreizung zur Grundplatte           |
| 6   | **Bodenplatte**                              |                                          |
| 7   | **Wärmeleitpaste**                           |                                          |
| 8   | **Kühlkörper** (Kühlrippen)                  | gibt die Wärme an die Luft ab            |

## Aufgabe 4 – Rechenaufgabe (14 P)

### a) 4-Bit-ADW nach sukzessiver Approximation, 0 … 8 V, $U_{\text{analog}} = 2{,}7$ V (6 P)

| Schritt | Vergleichsspannung $U_{\text{ref}}$ | Ergebnis | Bit |
|---|---|---|---|
| 1 | $4$ V | $2{,}7 < 4$ → **0** | Bit 3 $= 0$ |
| 2 | $2$ V | $2{,}7 > 2$ → **1** | Bit 2 $= 1$ |
| 3 | $2 + 1 = 3$ V | $2{,}7 < 3$ → **0** | Bit 1 $= 0$ |
| 4 | $2 + 0{,}5 = 2{,}5$ V | $2{,}7 > 2{,}5$ → **1** | Bit 0 $= 1$ |

Digitales Ergebnis: $\mathbf{0101_2 = 5_{10}}$, das entspricht dem Bereich **2,5 V … 3,0 V** (Stufe 5 bei LSB = 0,5 V).

### b) 8-Bit-Flash-ADW (2 P)
$$n_{\text{Komparatoren}} = 2^8 - 1 = \mathbf{255}$$

**Vorteil:** extrem schnelle Wandlung — alle Bits entstehen in einem Takt (Abtastraten im GS/s-Bereich), keine sequenzielle Approximation.

### c) Shunt-Messung: 400 A, $R_{Sh} = 1\ \text{m}\Omega$, Verstärkung 10, 12-Bit-ADW 0 … 4,096 V (4 P)
- Spannung am Shunt: $U_{Sh} = I \cdot R_{Sh} = 400\ \text{A} \cdot 1\ \text{m}\Omega = \mathbf{0{,}4\ \text{V}}$
- ADW-Eingangsspannung: $U_E = 10 \cdot 0{,}4\ \text{V} = \mathbf{4{,}0\ \text{V}}$
- $\text{LSB} = \dfrac{4{,}096\ \text{V}}{4096} = \mathbf{1\ \text{mV}}$
- kleinste auflösbare Stromänderung: $\Delta I = \dfrac{\text{LSB}}{10 \cdot R_{Sh}} = \dfrac{1\ \text{mV}}{10 \cdot 1\ \text{m}\Omega} = \mathbf{0{,}1\ \text{A}}$

### d) Abtastrate bei 10 kHz Signalanteil (2 P)
$$f_A \ge 2 \cdot 10\ \text{kHz} = \mathbf{20\ \text{kHz}}$$
Grundlage: **Nyquist-Shannon-Abtasttheorem**.
## Aufgabe 5 – Offene Begründungsfrage (12 P)

**Zwei Probleme im Testlauf:** (1) IGBT-Chips überhitzen bei Bergfahrten mit hoher Last. (2) Bei feuchter, verschmutzter Umgebung (Streusalz im Winter) Isolationsfehler zwischen den Modulanschlüssen.

### Problem 1 — Überhitzung

- **Ursachen:** hohe Leit-/Schaltverluste (Dauerlast, 800 V); Kühlkörper zu klein / Luftdurchsatz gering; Wärmeleitpaste zu dick oder ausgehärtet; ungleichmäßiger Anpressdruck → Hotspots, Lötstellen-Delamination; Schaltfrequenz zu hoch oder Gatewiderstand zu groß.
- **Maßnahmen (mind. zwei):**
  - **Wärmeabfuhr:** größerer Kühlkörper + Lüfter, dünne Wärmeleitpaste/-folie, definierter Anpressdruck (Federklemmen), AlN statt Al₂O₃.
  - **Verluste:** Schaltfrequenz runter, Gatewiderstand/Ansteuerung optimieren, IGBT mit kleinerem $U_{CE,sat}$.
  - **Überwachung:** NTC im Modul, Derating ab definierter Temperatur, Temperaturmodell in der Steuerung.

### Problem 2 — Isolationsfehler bei Feuchte und Salz

- **Ursachen:** zu kleine **Kriechstrecken**; Feuchtefilm + Salzablagerungen → leitfähiger Belag; Flussmittelreste aus der Fertigung; undichtes Gehäuse (Kondensation); fehlende Schutzbeschichtung.
- **Maßnahmen (mind. zwei):**
  - **Kriechstrecken:** Rippen/Nuten, größere Anschlussabstände, Schlitze zwischen den Potentialen (Bemessung nach Verschmutzungsgrad).
  - **Oberfläche:** **Conformal Coating** (Silikongel, Parylene) bzw. Verguss; Reinigung nach der Fertigung.
  - **Gehäuse:** IP54/IP67 mit Dichtungen + **Druckausgleichsmembran**, ggf. Gehäuseheizung; Nachweis Salzsprühnebeltest + Isolationsmessung.

## Quellen (Testfotos)

- [[5aHel - 2026-12-01 14.34.23 (12).jpg]] — Seite 1
- [[5aHel - 2026-12-01 14.34.23 (13).jpg]] — Seite 2
- [[5aHel - 2026-12-01 14.34.23 (14).jpg]] — Seite 3
- [[5aHel - 2026-12-01 14.34.23 (15).jpg]] — Seite 4

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe A]] · [[Musterantworten Gruppe B]] · [[Musterantworten Gruppe C]] · [[Musterantworten Gruppe D]]
