---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: D
art: übungstest
punkte: 50
---
# Übungstest – Gruppe D

## Einleitung – Seilbahn-Talstation

In der Talstation einer Tiroler Seilbahn werden die ein- und ausfahrenden Kabinen mit **Lichtschranken** erfasst. Als Empfänger dienen **Si-Photodioden**, deren Photostrom über einen **Impedanzverstärker** in eine Spannung umgewandelt wird. Für die Notbeleuchtung der Station sind zusätzlich **Photoelemente** (Solarzellen) installiert.

Alle Messwerte werden von **Analog-Digital-Wandlern** digitalisiert und an die Steuerung übertragen. Der Hauptantrieb der Seilbahn wird über einen Frequenzumrichter mit IGBT-Modulen betrieben.

## Aufgabe 1 – Multiple Choice (8 P)

*Kreuze jeweils die **eine** richtige Antwort an (je 2 Punkte).*

**1.** Welche Aussage über den Photowiderstand ist richtig?

- [ ] a) Er ist ein sperrschichtfreies Halbleiterbauelement.
- [ ] b) Er nutzt den äußeren photoelektrischen Effekt.
- [ ] c) Er besteht aus einem evakuierten Glaskolben.
- [ ] d) Er besitzt einen pn-Übergang wie eine Photodiode.

**2.** Welchen Wellenlängenbereich kann das menschliche Auge wahrnehmen?

- [ ] a) ca. 40 … 80 nm
- [ ] b) ca. 400 … 800 nm
- [ ] c) ca. 4 … 8 µm
- [ ] d) ca. 400 … 800 µm

**3.** Wie viele Quantisierungsstufen besitzt ein 10-Bit-ADW?

- [ ] a) 10
- [ ] b) 100
- [ ] c) 1023
- [ ] d) 1024

**4.** Welche Aussage über den TRIAC ist richtig?

- [ ] a) Er steuert Wechselströme in beiden Halbwellen (1. und 3. Quadrant).
- [ ] b) Er ist eine 3-Schicht-Diode ohne Steueranschluss.
- [ ] c) Er kann nur Gleichströme schalten.
- [ ] d) Er wird über ein isoliertes Gate leistungslos angesteuert.

## Aufgabe 2 – Lückentext: Photoelement (8 P)

*Ergänze die Lücken (je 1 Punkt).*

Bei Photoelementen wird als Sensoreffekt der (1) __________ genutzt. Man unterscheidet drei Betriebsarten. Im (2) __________ fließt der gesamte Photostrom als Durchlassstrom im Photoelement zurück; die Spannung steigt mit der Beleuchtungsstärke an und wird nicht größer als ca. (3) __________. Im (4) __________ fließt der ganze Photostrom durch den Außenkreis; wegen $U = 0$ V kann dem Photoelement keine elektrische (5) __________ entnommen werden. Im (6) __________ wird ein Widerstand parallel geschaltet, dessen Wert so gewählt wird, dass die Leistung optimal ist. Der Betrieb mit einem (7) __________ verbessert die Nichtlinearität der Übertragungskennlinie. Die spektrale Empfindlichkeit liegt bei Silizium-Photoelementen bei ca. (8) __________.

## Aufgabe 3 – Bildbeschriftung: PN-Photodiode im Betrieb (8 P)

*Das Bild zeigt den Schnitt durch eine PN-Photodiode im Betrieb. Benenne die nummerierten Elemente (je 1 Punkt).*

![[5aHel - 2026-12-01 14.34.23 (17).jpg]]

| Nr. | Bezeichnung | Nr. | Bezeichnung |
|---|---|---|---|
| 1 |  | 5 |  |
| 2 |  | 6 |  |
| 3 |  | 7 |  |
| 4 |  | 8 |  |

## Aufgabe 4 – Rechenaufgabe (14 P)

**a) Impedanzverstärker (3 P)**
Bei Beleuchtung liefert die Photodiode der Lichtschranke einen Photostrom von $I_P = 20\ \mu\text{A}$. Der Impedanzverstärker hat einen Rückkopplungswiderstand $R_F = 100\ \text{k}\Omega$. Berechne den Betrag der Ausgangsspannung. Formel: $U_A = I_P \cdot R_F$

**b) 10-Bit-ADW (7 P)**
Diese Spannung wird mit einem 10-Bit-ADW im Eingangsbereich 0 … 2,5 V gewandelt. Berechne die Anzahl der Stufen, die LSB-Spannung sowie den ausgegebenen Digitalwert für $U_E = 2{,}0$ V dezimal und hexadezimal (der Wandler rundet ab).

**c) Quantisierungsfehler (2 P)**
Wie groß ist der maximale Quantisierungsfehler bei $U_E = 2{,}0$ V in Prozent des Messwerts?

**d) Dual-Slope-ADW (2 P)**
Zum Vergleich wird ein integrierender ADW (Dual-Slope) mit der Integrationszeit $T_1 = 20$ ms und $U_{\text{ref}} = 2{,}5$ V verwendet. Berechne die Entladezeit $t_2$ für $U_E = 2{,}0$ V. Formel: $t_2 = T_1 \cdot \dfrac{U_E}{U_{\text{ref}}}$

## Aufgabe 5 – Offene Begründungsfrage (12 P)

Die Lichtschranken in der Talstation sollen die Kabinen auch bei hoher Durchfahrtsgeschwindigkeit (ca. 6 m/s) sicher erkennen. Sie sind im Freien montiert und damit Sonnenlicht, Schnee und Temperaturen bis −25 °C ausgesetzt. Ein Techniker möchte aus Kostengründen **Photowiderstände statt PIN-Photodioden** verwenden.

Beurteile diesen Vorschlag. Vergleiche dazu beide Sensoren hinsichtlich Funktionsprinzip, Ansprechgeschwindigkeit und Eignung für diese Anwendung und triff eine begründete Entscheidung. Nenne zusätzlich **eine Maßnahme**, um Störungen durch Sonnenlicht zu verringern.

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
- [[Musterantworten Gruppe D]] — Lösungen zu diesem Bogen
- [[Übungstest Gruppe A]] · [[Übungstest Gruppe B]] · [[Übungstest Gruppe C]] · [[Übungstest Gruppe E]]
