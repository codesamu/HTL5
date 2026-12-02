---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: C
art: übungstest
punkte: 50
---
# Übungstest – Gruppe C

## Einleitung – Photovoltaik-Anlage und Beleuchtung einer HTL

Eine HTL betreibt eine **Photovoltaik-Anlage**; der Wechselrichter ist mit Leistungshalbleitern aufgebaut. Eine **PSD** übernimmt die Nachführung der Module, eine **Dämmerungsschaltung** schaltet die Außenbeleuchtung. Die Messwerte werden über **ADW** digitalisiert und an die Steuerung übertragen.

## Aufgabe 1 – Multiple Choice (8 P)

*Kreuze jeweils die **eine** richtige Antwort an (je 2 Punkte).*

**1.** Welcher Photodiodentyp nutzt einen Lawineneffekt zur inneren Verstärkung?

- [ ] a) PN-Photodiode
- [ ] b) PIN-Photodiode
- [ ] c) APD (Avalanche-Photodiode)
- [ ] d) Photodiodenarray

**2.** In welcher Größenordnung liegt die Grenzfrequenz eines Photomultipliers?

- [ ] a) ca. 1 kHz
- [ ] b) ca. 1 MHz
- [ ] c) ca. 1 GHz
- [ ] d) ca. 1 THz

**3.** Welcher DAW benötigt für 8 Bit bereits 255 Widerstände oder Stromquellen?

- [ ] a) R-2R-Netzwerk
- [ ] b) thermometerkodierter DAW
- [ ] c) Pulsweitenmodulator
- [ ] d) Oversampling-DAW

**4.** Welche Aussage über den DIAC ist richtig?

- [ ] a) Er besitzt einen Gate-Anschluss zur Zündung.
- [ ] b) Er ist eine 3-Schicht-Diode ohne Steueranschluss und schaltet bei Überschreiten der Durchbruchspannung bidirektional durch.
- [ ] c) Er besteht aus zwei antiparallelen Thyristoren mit gemeinsamem Gate.
- [ ] d) Er kann nur Gleichströme schalten.

## Aufgabe 2 – Lückentext: Analog-Digital-Wandler (8 P)

*Ergänze die Lücken mit den passenden Begriffen aus dem Wortspeicher. Nicht alle Begriffe werden benötigt (je 1 Punkt).*

> **Wortspeicher:** Zahlenwert · Sample-and-Hold-Schaltung · Kondensator · Spule · Nyquist-Shannon · Ohm'schen · Aliasing · Blooming · Dither · Aperturfehler · Offsetfehler · monoton · logarithmisch

Ein ADW wandelt eine analoge Größe in einen (1) __________ um. Damit sich das Signal während der Konvertierungszeit nicht ändert, verwendet man eine (2) __________, die prinzipiell aus einem (3) __________ und einem elektronischen Schalter besteht. Die Abtastfrequenz muss nach dem (4) __________-Theorem mehr als doppelt so groß sein wie die höchste Signalfrequenz. Wird diese Bedingung verletzt, entstehen Abtastverzerrungen, das sogenannte (5) __________. Wird dem Eingangssignal vor der Wandlung ein kleines Rauschsignal hinzugefügt, spricht man von (6) __________. Der durch Clock-Jitter des Abtastsignals verursachte Fehler heißt (7) __________. Ein Wandler ist (8) __________, wenn bei steigender Eingangsgröße die Ausgangsgröße steigt oder zumindest gleich bleibt.

## Aufgabe 3 – Bildbeschriftung: SAR-ADW als Blockschaltbild (8 P)

*Das Bild zeigt das Blockschaltbild eines ADW nach dem Verfahren der sukzessiven Approximation. Benenne die nummerierten Blöcke und Signale (je 1 Punkt).*


![[5aHel - 2026-12-01 14.34.23 (4).jpg]]

| Nr. | Bezeichnung | Nr. | Bezeichnung |
|---|---|---|---|
| 1 |  | 5 |  |
| 2 |  | 6 |  |
| 3 |  | 7 |  |
| 4 |  | 8 |  |

## Aufgabe 4 – Rechenaufgabe (14 P)

**a) 8-Bit-DAW (R-2R-Netzwerk) (6 P)**
Der Wandler mit $U_{\text{ref}} = 10$ V erhält das Datenwort $1011\,0100_2$. Berechne den Dezimalwert, die Spannung eines LSB und die Ausgangsspannung. Formel: $U_A = U_{\text{ref}} \cdot \dfrac{Z}{2^n}$

**b) PWM-DAW (4 P)**
Ein PWM-DAW arbeitet mit Rechteckimpulsen der Amplitude 12 V und der Frequenz 20 kHz. Nach dem Tiefpass soll ein Mittelwert von 3,6 V entstehen. Berechne das Tastverhältnis und die Einschaltdauer $t_{\text{ein}}$.

**c) Abtastung (4 P)**
Das Einstrahlungssignal enthält Frequenzanteile bis 1,5 kHz und wird mit 2 kHz abgetastet. Beurteile, ob diese Abtastung zulässig ist, und gib die Mindestabtastrate an.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

Für die Außenbeleuchtung (230 V Wechselspannung, dimmbare Leuchten) soll eine Dämmerungsschaltung mit Helligkeitssteuerung gebaut werden. Schüler **A** schlägt einen **Photowiderstand** als Sensor und einen **Triac mit Diac-Zündung** als Stellglied vor. Schüler **B** schlägt eine **Si-Photodiode** und einen einzelnen **N-Kanal-MOSFET** vor.

Beurteile beide Vorschläge hinsichtlich Sensor und Leistungsbauteil und entscheide begründet, welcher Vorschlag für diese Anwendung besser geeignet ist.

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
- [[Musterantworten Gruppe C]] — Lösungen zu diesem Bogen
- [[Übungstest Gruppe A]] · [[Übungstest Gruppe B]] · [[Übungstest Gruppe D]] · [[Übungstest Gruppe E]]
