---
tags:
  - hwe
  - signalaufbereiter
---

# Signalaufbereiter

**Samuel Fronthaler · 5AHEL · 09.12.2026**

Ein verrauschtes Signal (0 … 5 V, mit Spitzen über 3,3 V und unter 0 V) soll auf einen ESP32-GPIO gebracht werden. Beides – Filter und Schmitt-Trigger selbst aufbauen.

| Parameter        | Vorgabe                                  |
| ---------------- | ---------------------------------------- |
| LOW              | 0 … 1,0 V                                |
| Übergangsbereich | 1,0 … 2,0 V → letzter Zustand bleibt     |
| HIGH             | 2,0 … 3,3 V                              |
| Ausgang          | 0 V / 3,3 V (CMOS)                       |
| Störspitzen      | bis +5 V und −1 V, dürfen nicht schalten |
| Versorgung       | 3,3 V vom ESP-Board                      |

![[Signalaufbereiter-Brainstorm.jpg|474]]

---

## 1 Schaltung

```mermaid
flowchart LR
  A["U_in<br/>0…5 V, verrauscht"] --> B["Klemmschutz<br/>R5 + D1/D2"]
  B --> C["Tiefpass 2. Ordnung<br/>2× 15k / 2× 100n"]
  C --> D["Impedanzwandler<br/>U2"]
  D --> E["Schmitt-Trigger<br/>U1<br/>1,06 V / 1,86 V"]
  E --> F["U_out<br/>0 / 3,3 V"]
```

![[Pasted image 20261209155016.png|@darkmode|700]]


| Ref | Wert | Funktion |
|---|---|---|
| R1 | 2k2 | Mitkopplung (Hysterese) |
| R2 | 9k1 | Mitkopplung (Hysterese) |
| R3, R4 | 12k / 10k | V_REF-Teiler → 1,50 V |
| R5 | 15k | Eingangswiderstand, 1. Filterstufe, Strombegrenzung |
| R6 | 15k | 2. Filterstufe |
| R7 | 1k | Schutz für den GPIO |
| C1, C2 | 100n | Filterkondensatoren |
| C3 | 100n | hält V_REF ruhig |
| D1, D2 | BAT85 | klemmen auf 3V3 / GND |
| U1, U2 | MCP601 | Schmitt-Trigger / Impedanzwandler |

---

## 2 Warum diese Schaltung

### 2.1 Filter vor dem Trigger

Der Schmitt-Trigger macht die Entscheidung ob ein Signal High oder Low ist. Treibt ein Rauschpeak ihn über die Schwelle, ist die Flanke am ESP schon passiert – ein Filter dahinter könnte sie nur verzögern, nicht rückgängig machen. Filtern muss man also vor der Entscheidung, wo das Signal noch analog und breitbandig ist. Hinter dem Trigger wäre ein Filter sogar schädlich: er verschleift nur die sauberen 0/3,3-V-Flanken und macht sie für den CMOS-Eingang langsam.

### 2.2 Tiefpass 2. Ordnung, passiv

Eine RC-Stufe (−20 dB/Dekade) lässt von einer 1 ms breiten 5-V-Spitze noch **2,3 V** übrig – das liegt über der oberen Schwelle von 1,86 V, die Schaltung würde also auf den Störer schalten. Zwei Stufen (−40 dB/Dekade) drücken dieselbe Spitze auf **0,87 V**. Der zweite 15k/100n-Satz senkt die Restspitze damit auf ein Drittel.

Passiv , weil bei 40 Hz kein zweiter OPV nötig ist, keine Stabilitäts- oder Offsetfrage entsteht und der Gleichspannungspegel exakt 1:1 durchgeht. Der Nachteil – die zweite Stufe belastet die erste.

### 2.3 Impedanzwandler U2

Beim nicht invertierenden Schmitt-Trigger liegt der Innenwiderstand der Quelle in Reihe zu R1 und geht direkt in die Schwelle ein:

$$V_{TH\uparrow}=V_{REF}\left(1+\frac{R_1+R_{Quelle}}{R_2}\right)$$

Der Filter hat am Ausgang **R5 + R6 = 30 kΩ**. Damit wäre k = 32,2k/9,1k und die obere Schwelle läge bei **6,8 V** – die Schaltung würde nie schalten, und der Wert wäre obendrein frequenzabhängig. U2 als Spannungsfolger macht daraus ≈ 0 Ω, erst damit stimmen die berechneten Schwellen.

### 2.4 Warum der MCP601

- **Rail-to-Rail Ein- und Ausgang** bei 3,3 V. Ein LM358 könnte bei 3,3 V weder 3,3 V ausgeben (nur bis V+ − 1,5 V) noch bis 0 V herunter – beide Pegel sind hier Pflicht.
- **Versorgung ab 2,7 V**, also direkt aus dem ESP-Board.
- **DIP-8** – auf Lochraster steckbar, kein SMD-Löten.
- **130 µA** Ruhestrom und **1 pA** Eingangsstrom: belastet weder V_REF noch den Filterausgang.
- Kein Komparator (LM393): Open Collector braucht einen Pull-up, der die Hysterese verfälscht, und sein Eingangsbereich reicht bei 3,3 V nur bis 1,8 V – die obere Schwelle liegt darüber.

---

## 3 Berechnung und Dimensionierung

### 3.1 Tiefpass

Zwei identische Stufen, τ = 15 kΩ · 100 nF = **1,5 ms**. Weil die zweite Stufe die erste belastet, gilt nicht das Produkt zweier Einzelpole, sondern

$$H(s)=\frac{1}{1+3sRC+s^2R^2C^2}$$

mit zwei reellen Polen bei **40,5 Hz** und **277,8 Hz** (keine Überhöhung) und **f_c = 39,7 Hz**.
$s=j\omega$

| f | 10 Hz | 50 Hz | 100 Hz | 1 kHz | 10 kHz |
|---|---|---|---|---|---|
| \|H\| | −0,26 dB | −4,2 dB | −9,0 dB | **−39 dB** | **−79 dB** |

**Störspitzen** (5-V-Sprung, Spannung am Filterausgang):

| Breite | 1 ms | 2 ms | 3 ms | 5 ms |
|---|---|---|---|---|
| U | 0,87 V | 1,65 V | 2,32 V | 3,27 V |

Eine Störung muss also **breiter als ≈ 2,3 ms** sein, um überhaupt die obere Schwelle zu erreichen.

**Nutzsignal** (echte 0 → 3,3-V-Flanke): 1,06 V nach 2,1 ms, 1,86 V nach 3,9 ms. Das Signal darf sich daher nicht schneller als ca. alle 4 ms ändern – brauchbar bis etwa **20 Hz**.

### 3.2 Warum f_c ≈ 40 Hz

Die Grenzfrequenz ist kein freier Parameter – sie liegt zwischen zwei harten Grenzen:

| Randbedingung | Zahlenwert | Wirkung |
|---|---|---|
| 1-ms-Störspitze muss unter 1,86 V bleiben | 0,87 V bei τ = 1,5 ms | f_c darf nicht höher |
| echte Flanke soll in wenigen ms schalten | 3,9 ms bis 1,86 V | f_c darf nicht tiefer |

**Nach oben begrenzt durch die Störspitzen.** Für Zeiten kurz gegen τ wächst die Sprungantwort quadratisch mit t/τ – eine halbierte Zeitkonstante vervierfacht also die Restspitze. Mit f_c = 80 Hz (τ = 0,75 ms) kämen aus derselben 1-ms-Spitze **1,69 V**, und schon eine 1,1 ms breite Störung erreichte die obere Schwelle. Bei 40 Hz bleibt die 1-ms-Spitze auf **0,87 V**, also Faktor 2 unter der Schwelle; zum Schalten braucht ein Störer mindestens 2,3 ms.

**Nach unten begrenzt durch die Flankenzeit.** Die Verzögerung skaliert mit τ: bei 20 Hz wären es 8 ms, bei 10 Hz 16 ms, und die nutzbare Signalfrequenz sänke auf 10 bzw. 5 Hz. Für Taster und Lichtschranken unbrauchbar.

**Dazwischen liegt der Kompromiss:** τ = 1,5 ms – eine 1-ms-Spitze (≈ 0,7 τ) wird auf 17 % gedrückt, eine echte Flanke braucht 2,6 τ ≈ 4 ms bis zur Schwelle.

**Warum genau 15 kΩ und 100 nF?**

- R5 muss ohnehin groß sein, weil es den Klemmschutzstrom begrenzt (100 µA bei 5 V) – also **≥ 15 kΩ**.
- **R5 = R6** hält die Übertragungsfunktion einfach (3RC) und beide Pole reell.
- **100 nF** ist der billigste Keramikkondensator; mit 15 kΩ ergibt das τ = 1,5 ms. (10k/150n oder 22k/68n gäben dieselbe Zeit, aber 150 nF ist keine E-Reihe und 22 kΩ lässt weniger Klemmschutzstrom zu.)
- 40 Hz sind außerdem weit unter dem, was der Filter an Rauschen sieht: **250× kleinere Bandbreite** als 10 kHz, also 24 dB weniger Rauschleistung.

### 3.3 Referenz und Schwellen

$$V_{REF}=3{,}3\,\text{V}\cdot\frac{10\,\text{k}}{12\,\text{k}+10\,\text{k}}=\mathbf{1{,}500\ V}$$

Mit k = R1/R2 = 2,2k/9,1k = 0,2418:

$$V_{TH\uparrow}=V_{REF}(1+k)=\mathbf{1{,}86\ V}\qquad
V_{TH\downarrow}=V_{TH\uparrow}-V_{DD}\,k=\mathbf{1{,}06\ V}$$

Hysterese **0,80 V**.

| Größe             | Vorgabe   | Auslegung  |
| ----------------- | --------- | ---------- |
| Schwelle steigend | ≤ 2,0 V   | 1,86 V     |
| Schwelle fallend  | ≥ 1,0 V   | 1,06 V     |
| Ausgangspegel     | 0 / 3,3 V | 0 / 3,3 V  |

Die Schwellen liegen bewusst **innen** im Band: bei 1-%-Widerständen und ±3 % Versorgung wandern sie nur auf 1,03 … 1,10 V bzw. 1,81 … 1,92 V. Wären sie auf 1,00/2,00 V gelegt, würde schon die Toleranz die Garantiegrenze verletzen.

### 3.4 Eingangsschutz

- **R5 = 15 kΩ** begrenzt den Strom: bei 5 V fließen (5 V − 3,5 V)/15 kΩ ≈ **100 µA**, bei −1 V ca. 20 µA. BAT85 verträgt 30 mA.
- **D1** klemmt positive Spitzen auf ≈ **3,5 V**, **D2** negative auf ≈ **−0,2 V** – beides innerhalb der Absolutgrenzen des MCP601.
- R5 ist gleichzeitig das erste Filterelement.

### 3.5 Sonstiges

- **R7 = 1 kΩ** zum GPIO: begrenzt den Strom, falls der Pin versehentlich Ausgang ist. Mit < 10 pF Pin-Kapazität ergibt das 10 ns – kein messbarer Einfluss.
- **C3 = 100 nF** an V_REF: der Teiler hat 5,45 kΩ Innenwiderstand, damit wird er zum Tiefpass mit **290 Hz**. Störungen auf der 3V3-Schiene erreichen die Schwellen nur noch gedämpft.
- **Keine Abblockkondensatoren** an den OPs: 130 µA Ruhestrom und 160 µA Schaltstrom brauchen sie nicht.

---

## 4 Simulation

Gerechnet mit ngspice über den KiCad-Simulator. Die Signalquelle ist – wie in der HTL-Library – eine **Stromquelle**, mit R8 = 1 kΩ als Norton-Widerstand (1 mA ≙ 1 V).

| Element | Modell | Einstellung |
|---|---|---|
| I1 (AC) | `PCM_InHouse_Libary:ISIN` | `dc=0 ampl=0 f=1k ac=1m` → 1 V am Eingang = 0 dB |
| I2 (Sprung) | `PCM_InHouse_Libary:IPULSE` | `y1=0 y2=3,3m td=1m tr=1u tf=1u tw=20m per=1` |
| I3 (Testsignal) | `Simulation_SPICE:IPWL` | `pwl="…"`, 115 Wertepaare 40…145 ms: 10-Hz-Rechteck 0,1/3,2 V, Rauschen ±0,2 V, Spitzen 5 V und −1 V |
| V1 | `PCM_InHouse_Libary:VDC` | 3,3 V |
| U1, U2 | `kicad_builtin_opamp` | `GAIN=2e6 POLE=1,4 VOFF=2m ROUT=60` |
| D1, D2 | D-Modell | `IS=20n N=1,05 RS=0,5 CJO=10p` |

**AC:** `ac dec 200 1 100k` · **Transient (Sprung):** `tran 10u 40m 0 10u` · **Transient (Testsignal):** `tran 20u 150m 40m 20u`

### 4.1 Amplitudengang

![[Pasted image 20261209155228.png]]

| f | 10 Hz | 40 Hz | 1 kHz | 10 kHz |
|---|---|---|---|---|
| Simulation | −0,38 dB | −3,29 dB | **−39,9 dB** | **−79,5 dB** |

Gleichspannung −0,10 dB, **−3 dB bei 38,5 Hz**.

### 4.2 Sprungantwort

Der Sprung liegt bei t = 1 ms, die fallende Flanke bei 21 ms.

![[Pasted image 20261209160607.png]]

| Messgröße | Simulation |
|---|---|
| Schalten steigend | **1,866 V** |
| Schalten fallend | **1,069 V** |
| Hysterese | **0,797 V** |
| Verzögerung steigend / fallend | **4,06 / 5,23 ms** |
| Ausgang HIGH / LOW | 3,306 V / −0,006 V |

### 4.3 Realistisches Eingangssignal

Signal wie in der Aufgabenstellung: ein 10-Hz-Rechteck (0,1 V / 3,2 V) mit ±0,2 V Rauschen, zwei 5-V-Spitzen (1 ms und 0,5 ms) in der Low-Phase und eine −1-V-Spitze (0,7 ms) in der High-Phase. Die Quelle **I3 (PWL)** liegt parallel zu I1/I2 auf `SIG_IN`; weil ihre erste Stütze bei 40 ms liegt, stört sie die Sprungantwort nicht. Die Stützstellen liegen knapp 1 ms auseinander, die Flanken des Testsignals sind deshalb rund 1 ms breit.

![[Pasted image 20261209162826.png]]

| Ereignis | SIG_IN | SIG_FILT | UOUT |
|---|---|---|---|
| 5-V-Spitze, 1 ms (50 ms) | 4,79 V | 0,98 V | bleibt LOW |
| 5-V-Spitze, 0,5 ms (57,4 ms) | 4,79 V | 1,00 V | bleibt LOW |
| −1-V-Spitze, 0,7 ms (80 ms) | −0,80 V | 3,19 → 2,39 V | bleibt HIGH |
| Nutzflanke 0 → 3,3 V (67 ms) | 3,2 V | 1,87 V bei 70,6 ms | HIGH ab 70,6 ms |
| Nutzflanke 3,3 → 0 V (117 ms) | 0,1 V | 1,07 V bei 122,6 ms | LOW ab 122,6 ms |

Im Bild ist die Hysterese direkt sichtbar: die rote Kurve kreuzt die grüne V_REF-Linie (1,50 V) schon bei 69,6 ms, U_out schaltet aber erst 1 ms später bei 1,87 V.

Das Signal läuft sauber durch: die Nutzflanken kommen mit 3,6 bzw. 5,6 ms Verzögerung an, keine der drei Spitzen erzeugt eine Fehlflanke. Die 5-V-Spitzen werden nur vom Filter gedämpft – die Klemmen D1/D2 sitzen hinter R5 und begrenzen den Strom in den Filter, nicht die Spannung an `SIG_IN`. Von den ±0,2 V Rauschen bleiben am Filterausgang rund 35 mV Welligkeit übrig; weil die dominante Polstelle bei 3,9 ms liegt, ist der Filter innerhalb der 50-ms-Halbperiode voll eingeschwungen (Plateau 3,19 V).

### 4.4 Vergleich mit der Rechnung

| Größe | Rechnung | Simulation |
|---|---|---|
| f_c | 39,7 Hz | 38,5 Hz |
| Dämpfung 1 kHz | −39,0 dB | −39,9 dB |
| Schwellen | 1,86 / 1,06 V | 1,866 / 1,069 V |
| Hysterese | 0,80 V | 0,797 V |

Die 3 % bei f_c kommen vom Quellwiderstand des Modells (1 kΩ in Reihe zu R5), die wenigen mV bei den Schwellen vom OP-Offset (2 mV). 

---

## 5 Auswertung

| Vorgabe | Auslegung | Simulation |
| --- | --- | --- |
| LOW 0 … 1,0 V | Schwelle fallend 1,06 V | 1,069 V |
| Übergang 1,0 … 2,0 V, letzter Zustand bleibt | Hysterese 0,80 V (1,07 / 1,87 V) | 0,797 V |
| HIGH 2,0 … 3,3 V | Schwelle steigend 1,86 V | 1,866 V |
| Ausgang 0 / 3,3 V | Rail-to-Rail-OPV | 0,00 / 3,32 V |
| Spitzen bis +5 V und −1 V schalten nicht | 1-ms-Spitze → 0,87 V | 0,98 V |

- **Filter und Trigger teilen sich die Aufgabe.** Der Filter drückt die 1-ms-Spitze auf 0,98 V – knapp die Hälfte der oberen Schwelle; erst ab ≈ 2,3 ms Breite käme eine Spitze darüber. Der Trigger entscheidet mit 0,80 V Hysterese, sodass die 35 mV Welligkeit und alles im Band 1,07 … 1,87 V den Zustand nicht mehr ändern.
- **Das realistische Signal läuft ohne Fehlflanke durch:** drei Spitzen bis 4,8 V und −0,8 V, zwei korrekte Nutzflanken mit 3,6 bzw. 5,6 ms Verzögerung – aus dem verrauschten 0…5-V-Eingang wird genau ein 0/3,3-V-Rechteck.
- **Die Klemme schützt nur den Strom:** an `SIG_IN` stehen weiter 4,8 V, hinter R5 bleiben davon 100 µA, am OPV-Eingang ≈ 3,5 V.
- Der **Impedanzwandler ist nicht optional** – ohne ihn läge die obere Schwelle bei 6,8 V.
- Preis dafür ist die Zeit: 4 … 6 ms pro Flanke, Nutzsignal bis ca. 20 Hz. Für Taster, Lichtschranken und langsame Sensoren reichlich, für schnelle Signale wäre diese Dimensionierung ungeeignet.
