---
tags:
  - labor/wechs
---
## Aufgabenstellung

- [[Dateien/Laborübung Dreieck (WechS 2023.02.27).pdf]] – Aufgabenstellung

> (a) Bauen Sie einen nicht-invertierenden Schmitt-Trigger auf. Wählen Sie die Widerstände so, dass die Hysteresespannung kleiner als $10\,\text{V}$ ist. Die Betriebsspannung soll $\pm 12\,\text{V}$ sein. Schließen Sie zum Test eine Wechselspannung an.

## Vorgaben – Gruppe 2

| Größe | Vorgabe |
|---|---|
| Hysteresespannung $U_H$ | $4\,\text{V}$ |
| Signalamplitude Dreieck $U_{D,ss}$ | $7\,\text{V}$ |
| Signalfrequenz $f$ | $400\,\text{Hz}$ |
| Betriebsspannung | $\pm 12\,\text{V}$ |

In Aufgabe (a) zählt nur die Hysterese; Amplitude und Frequenz kommen erst mit Integrator und Spannungsteiler (b), (c), (g).

## Schaltung (a)

![[Pasted image 20261130083722.png|@darkmode|445]]

$R_1$ liegt zwischen Eingang $U_e$ und dem nicht-invertierenden Eingang, $R_2$ ist die Mitkopplung vom Ausgang auf den $+$-Eingang, der $-$-Eingang liegt auf Masse.

---

## Berechnung

### 1. Schaltschwellen

Im Umschaltpunkt gilt $U_+ = U_- = 0\,\text{V}$. Knotenregel am $+$-Eingang (Eingangsströme vernachlässigt):

$$
\frac{U_e - 0}{R_1} + \frac{U_a - 0}{R_2} = 0
\quad\Rightarrow\quad
U_e = -U_a\cdot\frac{R_1}{R_2}
$$

Der Ausgang liegt an der Sättigung, also $U_a = \pm U_{Sat}$. Damit sind die beiden Schwellen

$$
U_{S+} = +U_{Sat}\cdot\frac{R_1}{R_2},
\qquad
U_{S-} = -U_{Sat}\cdot\frac{R_1}{R_2}
$$

und die Hysteresespannung ist ihr Abstand:

$$
\boxed{\;U_H = U_{S+} - U_{S-} = 2\cdot U_{Sat}\cdot\frac{R_1}{R_2}\;}
$$

### 2. Wahl der Widerstände

Aufgelöst nach dem Widerstandsverhältnis:

$$
\frac{R_2}{R_1} = \frac{2\,U_{Sat}}{U_H}
$$

Mit $U_{Sat} \approx 10{,}5\,\text{V}$ (typischer Ausgangshub eines TL072 an $\pm 12\,\text{V}$) und $U_H = 4\,\text{V}$:

$$
\frac{R_2}{R_1} = \frac{2\cdot 10{,}5\,\text{V}}{4\,\text{V}} = 5{,}25
$$

Gewählt ($R_1$ niederohmig, damit der $+$-Eingang nicht von Offsetströmen dominiert wird):

$$
R_1 = 10\,\text{k}\Omega
\qquad
R_2 = 52{,}2\,\text{k}\Omega
\quad\Rightarrow\quad
\frac{R_1}{R_2} = \frac{10}{52{,}2} = 0{,}1916
$$

### 3. Kontrolle

| $U_{Sat}$ | $U_{S\pm}$ | $U_H$ |
|---|---|---|
| $10{,}5\,\text{V}$ (typisch) | $\pm 2{,}01\,\text{V}$ | $4{,}02\,\text{V}$ |
| $11\,\text{V}$ (Reserve) | $\pm 2{,}11\,\text{V}$ | $4{,}21\,\text{V}$ |
| $12\,\text{V}$ (ideal, Rail‑to‑Rail) | $\pm 2{,}30\,\text{V}$ | $4{,}60\,\text{V}$ |

Mit dem angenommenen $U_{Sat}=11\,\text{V}$:

$$
U_H = 2\cdot 11\,\text{V}\cdot\frac{10}{52{,}2} = 4{,}21\,\text{V}
\;\approx\; 4\,\text{V}
\qquad
U_{S\pm} = \pm 2{,}11\,\text{V}
$$

**Bedingung aus (a) erfüllt:** $U_H \approx 4{,}2\,\text{V} < 10\,\text{V}$ ✓ und die Zielvorgabe von $4\,\text{V}$ wird auf ca. $5\,\%$ getroffen.

### 4. Sättigungsspannung und Abgleich

$U_{Sat}$ ist der einzige unsichere Wert – er hängt vom OPV‑Typ und von der Last ab. Deshalb im Labor zuerst messen (Ausgang ohne Rückkopplung, Eingang übersteuert) und dann nachrechnen:

$$
R_2 = R_1\cdot\frac{2\,U_{Sat}}{U_H}
$$

Beispiel: $U_{Sat} = 10\,\text{V} \Rightarrow R_2 = 50\,\text{k}\Omega$; $U_{Sat} = 11\,\text{V} \Rightarrow R_2 = 55\,\text{k}\Omega$. Mit $R_2 = 47\,\text{k}\Omega + 10\,\text{k}\Omega$‑Trimmpoti lässt sich die Hysterese sauber auf $4\,\text{V}$ einstellen.

### 5. Test (Wechselspannung)

- Sinus am Eingang, Amplitude größer als die Schwelle, z. B. $3\,\text{V}_{peak}$ ($6\,\text{V}_{ss}$), $1\,\text{kHz}$.
- Ausgang: Rechteck zwischen $+U_{Sat}$ und $-U_{Sat}$, Kanten genau beim Überfahren der Schwellen.
- Im X‑Y‑Betrieb ($U_e$ horizontal, $U_a$ vertikal): Rechteck/Schleife, deren Breite die Hysterese $2\,U_{S\pm} = 4{,}2\,\text{V}$ zeigt.
- Eingang langsam von Hand verstellen: obere und untere Schwelle liegen bei $\pm 2{,}1\,\text{V}$ – der Abstand ist die Hysterese.

## Bauteile

| Bauteil     | Wert                                                               | Funktion                                |
| ----------- | ------------------------------------------------------------------ | --------------------------------------- |
| OPV1 / OPV2 | TL072 / TL082                                                      | Schmitt‑Trigger / Integrator            |
| $R_1$       | $10\,\text{k}\Omega$                                               | Eingang auf $+$-Eingang                 |
| $R_2$       | $52{,}2\,\text{k}\Omega$ (oder $47\,\text{k} + 10\,\text{k}$‑Poti) | Mitkopplung → Hysterese                 |
| $R_3$       | $10{,}7\,\text{k}\Omega$ ($1\,\%$)                                 | Integrator‑Eingang                      |
| $C$         | $100\,\text{nF}$ (Folie/FKP)                                       | Integrationskondensator (im Bild $C_1$) |
| $C_{Block}$ | $2\times 100\,\text{nF}$                                           | Abblocken der $\pm 12\,\text{V}$        |

Ergebnisse: $U_H = 4{,}21\,\text{V}$ (bei $U_{Sat}=11\,\text{V}$), Schwellen bei $\pm 2{,}11\,\text{V}$; Integrator $R_3 = 10{,}7\,\text{k}\Omega$, $C = 100\,\text{nF}$ → $f = 734\,\text{Hz}$ bei $7\,\text{V}$ Hub (ohne Teiler: $4{,}2\,\text{V}$, $1{,}2\,\text{kHz}$).

---

## (b) Invertierender Integrator

![[Pasted image 20261130093502.png|@darkmode|420]]

Ausgang OPV1 (Schmitt‑Trigger) über $R_3$ auf den $-$‑Eingang von OPV2, $C$ in der Rückkopplung, $+$-Eingang auf GND. Es gibt **keinen** Widerstand parallel zu $C$ – das ist der ideale Integrator. $R_1$ und $R_2$ aus (a) bleiben unverändert. Im Bild heißt der Eingangswiderstand $R_1$ und der Kondensator $C_1$; hier heißen sie $R_3$ und $C$, damit es keine Doppelbezeichnung mit (a) gibt.

### 1. Grundgleichung

Am $-$‑Eingang liegt Massepotential ($U_- = 0$), also fällt die ganze Eingangsspannung an $R_3$:

$$
I = \frac{U_e}{R_3}
$$

Dieser Strom lädt $C$ (er kann nirgends anders hin), und weil der Ausgang über $C$ zurückgeführt wird, gilt $U_a = -U_C$:

$$
U_a = -\frac{1}{C}\int I\,dt = -\frac{1}{R_3 C}\int U_e\,dt
\qquad\Rightarrow\qquad
\frac{dU_a}{dt} = -\frac{U_e}{R_3 C}
$$

Am Integrator‑Eingang liegt das Rechteck $\pm U_{Sat}$, damit ist die Steigung konstant:

$$
\dot U_a = \mp \frac{U_{Sat}}{R_3 C}
$$

Konstante Steigung, Vorzeichenwechsel bei jeder Schaltschwelle → **Dreieck**. Der Ausgangshub ist $U_{D,ss}$.

### 2. Frequenzgang

$$
G(f) = -\frac{1}{j\,2\pi f R_3 C},
\qquad
|G(f)| = \frac{1}{2\pi f R_3 C}
$$

- Betrag fällt mit $-20\,\text{dB/Dekade}$ (Bild unten links),
- bei $f_{|G|=1} = \dfrac{1}{2\pi R_3 C}$ ist $|G| = 1$: darunter Verstärker, darüber Integrator,
- für ein sauberes Dreieck muss die Grundfrequenz deutlich über $f_{|G|=1}$ liegen.

### 3. Dimensionierung von $R_3$ und $C$

Vorgegeben:

$$
R_3 = 10{,}7\,\text{k}\Omega,
\qquad
C = 100\,\text{nF}
\quad\Rightarrow\quad
R_3 C = 1{,}07\,\text{ms}
$$

Damit steht die Steigung fest:

$$
\dot U_a = \frac{U_{Sat}}{R_3 C} = \frac{11\,\text{V}}{1{,}07\,\text{ms}} = 10{,}3\,\text{V/ms}
$$

| Größe | Wert |
|---|---|
| $R_3C$ | $10{,}7\,\text{k}\Omega\cdot100\,\text{nF} = 1{,}07\,\text{ms}$ |
| Steigung | $11\,\text{V}/1{,}07\,\text{ms} = 10{,}3\,\text{V/ms}$ |
| Rampendauer für $7\,\text{V}$ | $7\,\text{V}/10{,}3\,\text{V/ms} = 0{,}68\,\text{ms}$ |
| Frequenz bei $7\,\text{V}$ Hub | $1/(2\cdot0{,}68\,\text{ms}) = 734\,\text{Hz}$ |
| Eckfrequenz $f_{|G|=1}$ | $1/(2\pi\cdot1{,}07\,\text{ms}) = 149\,\text{Hz}$ |
| $|G|$ bei $400\,\text{Hz}$ | $1/(2\pi\cdot400\,\text{Hz}\cdot1{,}07\,\text{ms}) = 0{,}37$ |

**Die Vorgabe $400\,\text{Hz}$ wird damit nicht erreicht:** $10{,}7\,\text{k}\Omega$ und $100\,\text{nF}$ ergeben bei $7\,\text{V}$ Hub rund $734\,\text{Hz}$. Für $400\,\text{Hz}$ müsste

$$
R_3 C = \frac{U_{Sat}}{2\,f\,U_{D,ss}} = \frac{11\,\text{V}}{2\cdot400\,\text{Hz}\cdot7\,\text{V}} = 1{,}96\,\text{ms}
$$

sein, also $R_3 \approx 19{,}6\,\text{k}\Omega$ bei $100\,\text{nF}$ (bzw. $C = 180\,\text{nF}$ bei $10{,}7\,\text{k}\Omega$ → $407\,\text{Hz}$). Heruntergetrimmt wird in (g) über $R_3$: von $10{,}7\,\text{k}\Omega$ aus geht das nur durch **Vergrößern** (z. B. $10{,}7\,\text{k}\Omega + 10\,\text{k}\Omega$‑Poti in Reihe).

### 4. Achtung: die Amplitude kommt vom Schmitt‑Trigger

Der Integrator hat keine eigene Amplitudeneinstellung. Im geschlossenen Kreis läuft er genau zwischen den beiden Schwellen von (a) hin und her, also ist die Dreieckamplitude

$$
U_{D,ss} = U_H = 4{,}21\,\text{V}
$$

und nicht $7\,\text{V}$. Mit $R_3C = 1{,}07\,\text{ms}$ folgt dann

$$
f = \frac{U_{Sat}}{2\,U_{D,ss}\,R_3 C}
= \frac{11\,\text{V}}{2\cdot4{,}21\,\text{V}\cdot1{,}07\,\text{ms}} = 1{,}22\,\text{kHz}
$$

(b) allein liefert also **4,2 V / 1,2 kHz**. Die $7\,\text{V}$ entstehen erst mit dem Spannungsteiler in (c): er schwächt das Dreieck um $m = U_H/7\,\text{V} = 0{,}60$ ab, dann sieht der Schmitt‑Trigger nur $0{,}60\cdot7\,\text{V} = 4{,}21\,\text{V}$, am Ausgang stehen die vollen $7\,\text{V}$. Die Frequenz ändert sich dadurch nicht ($734\,\text{Hz}$) – sie hängt nur von $R_3C$ und dem Hub ab.

### 5. Kein DC‑Arbeitspunkt

Der ideale Integrator hat bei $f = 0$ unendliche Verstärkung, also keinen definierten Arbeitspunkt:

- **Simulation:** Startet der Ausgang bei $0\,\text{V}$, bleibt er dort (labiler Gleichgewichtspunkt) – Startup‑Transient oder Anfangsbedingung nötig.
- **Real:** Offsetspannung, Biasströme und Leckstrom von $C$ laden den Kondensator gleichsinnig; das Dreieck wandert langsam nach oben oder unten, bis der OPV anschlägt. Das Rechteck wird dann unsymmetrisch.
- **Abhilfe:** $R_4 \ge 10\,R_3$ parallel zu $C$ (dann ist es der reale Integrator mit $v_0 = -R_4/R_3$; bei $R_4 = 220\,\text{k}\Omega$ ist die Abweichung von der Idealkurve $<1\,\%$) – oder mit Offset‑Trimmer arbeiten und die Messung kurz halten.

Im geschlossenen Kreis ist der Mittelwert des Rechtecks im Idealfall null, deshalb funktioniert die Schaltung dort trotzdem; der Fehler ist ein langsames Wegdriften des Dreiecks.

### 6. Test in (b)

- Eingang: Rechteck $0{,}5\,\text{V}_{ss}$, $1\,\text{kHz}$ (nicht $11\,\text{V}$ – sonst ist der Ausgang sofort am Anschlag).
- Ausgang: Rampen mit $10{,}3\,\text{V/ms}$; in $0{,}5\,\text{ms}$ Halbperiode sind das $5{,}1\,\text{V}_{ss}$ – gut sichtbar.
- Ohne Rückkopplung läuft der Ausgang nach $11\,\text{V}/10{,}3\,\text{V/ms} = 1{,}07\,\text{ms}$ in die Sättigung; das bestätigt die Steigung.
- Im X‑Y‑Betrieb (Eingang horizontal, Ausgang vertikal) entsteht das typische Rechteck‑Dreieck‑Bild.
