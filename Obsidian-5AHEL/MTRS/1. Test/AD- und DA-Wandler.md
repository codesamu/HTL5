---
tags:
  - mtrs/test-1
  - mtrs/messtechnik
---
Zusammenfassung von `Dateien/Präsentation ADW und DAW.ppt` (Klaus Bichler, überarbeitet von Philipp Eibl).
**Analog-Digital-Wandler** und **Digital-Analog-Wandler**.

## 1. Einleitung

- **ADW** (auch ADC, ADU, A to D): wandelt eine **analoge Größe** (meist Spannung oder Strom) in einen **Zahlenwert** (meist binär/hexadezimal).
- **DAW** (auch DAC, DAU, D to A): wandelt eine **Zahlengröße** in eine **analoge Größe**.
- **Anwendungsgebiete:** Audiotechnik, Videotechnik, Telekommunikation (Sender/Empfänger), Messtechnik (DMM, DSO), Sensorik (Temperatur, Kraft, Druck), Steuerungstechnik (Antriebe, PWM).

> Die Kennwerte und Begriffe gelten meist für **beide** Wandlungsrichtungen.

## 2. Begriffsbestimmungen

| Begriff | Bedeutung |
|---|---|
| **Auflösung** (resolution, oft $Q$) | Anzahl der diskreten Werte, die den analogen Bereich repräsentieren; meist als Zweierpotenz $2^n$ |
| **Wandelverhalten** | meist **linear**; in Sonderfällen logarithmisch |
| **Genauigkeit** (accuracy) | Fehlergröße, meist in **LSB** angegeben; Ursachen: falsche Quantisierung, Nichtlinearitäten |
| **Quantisierungsfehler** | **unvermeidbar**, liegt zwischen 0 und ±½ LSB |
| **Offset-, Verstärkungs-, Nichtlinearitätsfehler** | durch Bauteiltoleranzen; durch **Kalibrieren** beseitigbar |
| **INL / DNL** | integrale und differentielle Nichtlinearität |
| **Aperturfehler** | durch **Clock-Jitter** des Samplingsignals; Jitter = Abweichung von der idealen Periodendauer |
| **Abtastrate** | Anzahl der Wandlungen pro Zeiteinheit; für wirklichkeitsgetreue Abbildung **Nyquist-Shannon** einhalten |
| **Sample & Hold** | während der Konvertierungszeit darf sich das Signal nicht ändern; prinzipiell **Kondensator + elektronischer Schalter** |
| **Aliasing** | Abtaststörung/-verzerrung durch Verletzung des Nyquist-Shannon-Theorems (bekannt aus der visuellen Wahrnehmung) |
| **Dither** | kleines **weißes Rauschen** vor der Konvertierung → LSB wechselt zufällig zwischen 0 und 1 |
| **Oversampling** | Überabtastung + digitale Filterung: digitale Filter sind analoger in Güte, Bandbreite, Phasenverhalten überlegen; verbessert den **SNR** über die ganze Bandbreite |
| **Geschwindigkeit/Genauigkeit** | Konvertierungszeit ~ logarithmisch zur Auflösung; Geschwindigkeit und Genauigkeit stehen oft im Gegensatz |
| **Monotonie** | steigende Eingangsspannung → Ausgangsspannung steigt (oder bleibt gleich); bei großer **DNL** kann sie sinken → Problem bei **digitalen Potentiometern** |
| **Rauschen** | bauteilbedingt, unvermeidbar; begrenzt die Praxis auf **20–21 bit** (trotz 24 bit theoretisch); bei Audio ca. 1 µV |
| **THD+N** | Maß für alle unerwünschten Verzerrungen und Rauschen, in % des Gesamtsignals; wichtig bei kleinen/dynamischen Signalen |

## 3. Analog-Digital-Wandler

### Flash-ADC (direkt wandelnder ADC)
- **Reihe von Komparatoren**: jeder „zündet“ bei seiner zugeordneten Vergleichsspannung.
- Komparatorausgänge werden logisch zum digitalen Wert verarbeitet.
- **Anzahl Komparatoren: $2^n - 1$** (Praxis < 8 bit).
- **Sehr schnell** (bis GHz-Samplingraten), aber schaltungstechnisch aufwändig, teuer, **anfällig für Glitches**, hoher Leistungsverbrauch, große Eingangskapazität.

### Sukzessive Approximation (SAR)
- **Schrittweiser Vergleich** der Eingangsspannung mit einer zwischengespeicherten Vergleichsspannung.
- Neue Vergleichsspannung = **arithmetisches Mittel** der „möglichen“ Bereichsgrenzen.
- Zwischenspeicherung im **SAR** (successive approximation register).

**Beispiel** (Bereich 0…16 V, $U_{analog} = 6{,}3$ V):
| Schritt | Vergleich mit | Ergebnis |
|---|---|---|
| 1 | 8 V (Mittel 0/16) | $U_{analog} < U_{ref}$ |
| 2 | 4 V (Mittel 0/8) | $>$ |
| 3 | 6 V (Mittel 4/8) | $>$ |
| 4 | 7 V (Mittel 6/8) | $<$ |
| 5 | 6,5 V (Mittel 6/7) | $<$ |
| 6 | 6,25 V (Mittel 6/6,5) | $>$ |

→ Wiederholen, bis die gewünschte Auflösung/Genauigkeit erreicht ist (**binäre Suche**).

### Sigma-Delta-ADC ($\Delta\Sigma$)
- **Oversampling** und Integrieren der Eingangsspannung.
- Konvertierung in einem **1-bit-ADC**; Zwischenprodukt ist ein **PWM-Signal**, dessen arithmetisches Mittel der Eingangsspannung entspricht.
- **Rückführung** des Zwischensignals über **1-bit-DAC** auf den Eingang (Subtraktion/Addition → „Regelkreis“).
- **Digitale Filterung** am Ausgang: Reduktion auf die ursprüngliche Samplingrate, Verbesserung des Rauschverhaltens.

### ADW durch Rampenvergleich (Single-Slope)
- Mit Konvertierungsbeginn werden **Sägezahn** und **Zähler** gestartet.
- Komparator vergleicht Eingangsspannung und Sägezahn.
- Bei Erreichen des Wertes wird der **Zähler gestoppt**; Zählerstand → gewünschtes Format.

### Integrierender ADW (Dual-/Multi-Slope)
- Eingangsspannung wird **integriert** (Rampenspannung).
- Nach festgelegter Zeit wird die **Referenzspannung mit umgekehrter Polarität** angelegt.
- Die **Zeit bis $U = 0$ V** entspricht der Eingangsspannung; längere Entladung = höhere Auflösung.

## 4. Digital-Analog-Wandler

### Puls-Weiten-Modulator (PWM)
- **Tastverhältnis** von Pulsfolgen, **Glättung durch Tiefpass** → Mittelwert = gewünschtes Analogsignal.
- Hauptanwendung in der **Leistungselektronik** (Frequenzumrichter, USV).

### Oversampling-/interpolierender DAC
- Prinzip der PWM; Oversampling erlaubt **geringere interne Auflösung** (vergleichbar mit Delta-Sigma).
- Glättung durch Tiefpass; **hohe Linearität, geringe Kosten**; bis **100.000 Samples mit 24 bit**; sehr gutes Rauschverhalten.

### R-2R-Netzwerk (R-2R-Ladder)
- **Kaskade gewichteter Widerstände** mit Werten $R$ und $2R$.
- Genauigkeit hängt **stark von den Widerständen** ab; unerwünschte **Kapazitäten begrenzen die Geschwindigkeit**.

### Thermometerkodierter DAC
- Für jeden zu wandelnden Wert ein **eigener Widerstand bzw. eine Stromquelle**; Logik dekodiert den digitalen Wert auf einen Ausgang.
- **Hoher Schaltungsaufwand:** 8 bit benötigen bereits **255** Widerstände/Stromquellen.
- **Sehr genau, sehr schnell, sehr teuer**; Geschwindigkeiten bis ca. $10^9$ Samples.

## 5. Merksätze

- **Auflösung** = $2^n$ Stufen, **Genauigkeit** in LSB — beides nicht verwechseln.
- **Quantisierungsfehler** ist prinzipiell nicht vermeidbar (±½ LSB).
- **Nyquist-Shannon** nicht verletzen, sonst **Aliasing**; **Sample & Hold** hält den Wert während der Wandlung.
- Flash = **schnell & teuer**, SAR = **Allrounder**, Sigma-Delta = **hochauflösend & rauscharm**, Dual-Slope = **genau & langsam**.
- **Dither** gegen Korrelation, **Oversampling** gegen Rauschen.
