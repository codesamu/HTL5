---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: C
thema: Optische Sensoren · Leistungselektronik · AD/DA-Wandler
punkte: 50
erreicht: 45,5
---
# Musterantworten – Gruppe C

**Einleitung des Tests:** Photovoltaik-Anlage einer HTL, Wechselrichter mit Leistungshalbleitern, **PSD** für die Nachführung, **Dämmerungsschaltung** für die Außenbeleuchtung, Messwerte über **ADW** digitalisiert.
Dieser Bogen war ausgefüllt (45,5 / 50, Note 1) — die Antworten sind gegengeprüft.

## Aufgabe 1 – Multiple Choice (8 P)

| Nr. | Frage | Richtig | Begründung |
|---|---|---|---|
| 1 | Welcher Sensor hat die höchste Empfindlichkeit? | **c) Avalanche-Photodiode (APD)** | Innerer Verstärkungseffekt (Lawinenvervielfachung) — deutlich mehr als Photodiode/Phototransistor/LDR. |
| 2 | Grenzfrequenz einer optimierten Photodiode | **c) ca. 1 GHz** | Kleine Kapazität und kurze Laufstrecke erlauben GHz-Bandbreite. |
| 3 | DAW, der für 8 Bit bereits 255 Widerstände/Stromquellen braucht | **b) thermometerkodierter DAW** | $2^8 - 1 = 255$ gleiche Elemente; dafür garantiert monoton. |
| 4 | Aussage über den DIAC | **b) Er ist eine 3-Schicht-Diode ohne Steueranschluss und schaltet bei Überschreiten der Durchbruchspannung bidirektional durch.** | Zwei antiparallel wirkende Diodenstrecken, keine Gate-Elektrode. |

## Aufgabe 2 – Lückentext: Analog-Digital-Wandler (8 P)

> Ein ADW wandelt eine analoge Größe in einen (1) **Zahlenwert** um. Damit sich das Signal während der Konvertierungszeit nicht ändert, verwendet man eine (2) **Sample-and-Hold-Schaltung**, die prinzipiell aus einem (3) **Kondensator** und einem elektronischen Schalter besteht. Die Abtastfrequenz muss nach dem (4) **Nyquist-Shannon**-Theorem mehr als doppelt so groß sein wie die höchste Signalfrequenz. Wird diese Bedingung verletzt, entstehen Abtastverzerrungen, das sogenannte (5) **Aliasing**. Wird dem Eingangssignal vor der Wandlung ein kleines Rauschsignal hinzugefügt, spricht man von (6) **Dither**. Der durch Clock-Jitter des Abtastsignals verursachte Fehler heißt (7) **Aperturfehler**. Ein Wandler ist (8) **monoton**, wenn bei steigender Eingangsgröße die Ausgangsgröße steigt oder zumindest gleich bleibt.

## Aufgabe 3 – Bildbeschriftung: SAR-ADW als Blockschaltbild (8 P)

| Nr. | Bezeichnung | Erklärung |
|---|---|---|
| 1 | **Analoger Eingang** ($U_{\text{ein}}$) | zu wandelnde Messspannung |
| 2 | **Sample-and-Hold-Glied** | hält den Wert während der Wandlung |
| 3 | **Komparator** | vergleicht Eingang mit DAC-Ausgang |
| 4 | **SAR-Steuerlogik / Register** (sukzessive Approximation) | setzt die Bits von MSB nach LSB |
| 5 | **Digital-Analog-Wandler (DAC)** | erzeugt die Vergleichsspannung |
| 6 | **Referenzspannung** ($U_{\text{ref}}$) | Bezug für den DAC |
| 7 | **Rückkopplung** (Vergleichsergebnis zurück zur SAR-Logik) | bestimmt das nächste Bit |
| 8 | **Digitaler Ausgang** (Datenwort) | Ergebnis der Wandlung |

## Aufgabe 4 – Rechenaufgabe (14 P)

### a) 8-Bit-R-2R-DAW, $U_{\text{ref}} = 10$ V, Datenwort $1011\,0100_2$ (6 P)
$$D = 1011\,0100_2 = 128 + 32 + 16 + 4 = 180_{10}$$
$$\text{LSB} = \frac{10\ \text{V}}{256} = \mathbf{39{,}1\ \text{mV}}$$
$$U_A = D \cdot \text{LSB} = 180 \cdot \frac{10}{256}\ \text{V} = \mathbf{7{,}03\ \text{V}}$$

### b) PWM-DAW, 12 V Versorgung, 20 kHz, Mittelwert 3,6 V (4 P)
$$D = \frac{U_A}{U_B} = \frac{3{,}6}{12} = 0{,}3 \;\Rightarrow\; \mathbf{30\ \%}$$
Tastverhältnis 30 %, Periodendauer $T = \frac{1}{20\ \text{kHz}} = 50\ \mu\text{s}$:
$$t_{\text{ein}} = 0{,}3 \cdot 50\ \mu\text{s} = \mathbf{15\ \mu\text{s}}$$

### c) Abtastung eines 1,5-kHz-Signals mit 2 kHz (4 P)
Nyquist fordert $f_A \ge 2 \cdot 1{,}5\ \text{kHz} = 3\ \text{kHz}$; 2 kHz sind zu wenig → **unzulässig**, es entsteht **Aliasing** (Spiegel frequenz 0,5 kHz). Nötig: **mindestens 3 kHz**, in der Praxis 5–10-fach, also ca. 7,5–15 kHz.

## Aufgabe 5 – Offene Begründungsfrage (12 P)

**Situation:** 230-V-Außenbeleuchtung der HTL soll in der Dämmerung einschalten und sich dimmen lassen. Zwei Vorschläge:

- **A:** Photowiderstand + Diac + Triac
- **B:** Silizium-Photodiode + N-Kanal-MOSFET

**Musterantwort — A besser geeignet (Stichworte):**

- **Sensor:** Photowiderstand träge und nichtlinear → für langsame Dämmerungsmessung ausreichend; billig, robust, große Signale (kein Verstärker).
- **Leistungsteil:** **Diac + Triac** schaltet **AC direkt**, **Phasenanschnitt** → dimmen; Triac zündet in beiden Halbwellen, Diac liefert die Zündimpulse.
- **Warum B nicht:** Photodiode nur µA (Verstärker nötig); **MOSFET schaltet nur DC** → für 230 V AC Gleichrichter + Glättung + potentialgetrennte Ansteuerung; teurer, kein Vorteil.
- **Grenzen von A:** Oberwellen/Funkstörungen (Entstörfilter), keine galvanische Trennung, Flackern bei LED/EVG; professionell: Relais + Dimmbaustein/SSR.

**Fazit:** **A (Photowiderstand + Diac + Triac)** ist wirtschaftlicher und technisch passend; **B** nur bei schneller, präziser Messung an DC-Last sinnvoll.

## Quellen (Testfotos)

- [[5aHel - 2026-12-01 14.34.23.jpg]] — Seite 1
- [[5aHel - 2026-12-01 14.34.23 (1).jpg]] — Seite 2
- [[5aHel - 2026-12-01 14.34.23 (4).jpg]] — Seite 3
- [[5aHel - 2026-12-01 14.34.23 (5).jpg]] — Seite 4

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe A]] · [[Musterantworten Gruppe B]] · [[Musterantworten Gruppe D]] · [[Musterantworten Gruppe E]]
