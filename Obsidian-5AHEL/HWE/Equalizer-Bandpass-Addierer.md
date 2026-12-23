---
tags:
  - hwe
  - equalizer
  - schaltung
---

# Equalizer – Bandpass und Addierer

**Samuel Fronthaler · 5AHEL · 23.12.2026**

Übersicht: [[Equalizer-Lernplan]] · Grundlagen/TP/HP: [[Equalizer-Schaltung]] · KiCad-Schaltplan: [[Equalizer-KiCad-Schaltplan]] · Simulation: [[Equalizer-Simulation]] · Fachnotiz: [[HWE]]

---

## 1 Bandpass-Tiefpass – invertierend, fg = 29 kHz

$$A(P)=\frac{-R_2/R_1}{1+\omega_gC_1\!\left(R_2+R_3+\frac{R_2R_3}{R_1}\right)P+\omega_g^2C_1C_2R_2R_3P^2}$$

$$A_0=-\frac{R_2}{R_1},\quad a_1=\omega_gC_1\!\left(R_2+R_3+\frac{R_2R_3}{R_1}\right),\quad b_1=\omega_g^2C_1C_2R_2R_3$$

Wahl: A0 = −1 → R1 = R2. C1 = 10 nF, C2 = 100 nF (Verhältnis 10 ≥ 7,32).

$$R_2=\frac{a_1C_2-\sqrt{a_1^2C_2^2-4C_1C_2b_1(1-A_0)}}{4\pi f_g C_1C_2},\qquad R_3=\frac{b_1}{\omega_g^2C_1C_2R_2}$$

| Schritt | Wert |
| --- | --- |
| R2 (Quadratformel) | **172,3 Ω** |
| R1 = R2 (weil A0 = −1) | **172,3 Ω** |
| R3 | **271,2 Ω** (E24: 270 Ω) |

**Achtung – Widerspruch im Projekt:** Der Bericht nennt R2 = 227 Ω → 226 Ω und R3 = 205 Ω; der Schaltplan `BandPass.kicad_sch` hat RBT1 = 226 Ω, RBT2 = 172 Ω, RBT3 = 205 Ω. Sauber passt nur RBT1 = RBT2 = 172 Ω und RBT3 ≈ 271 Ω. Mit 172 Ω und 271 Ω sind a1 = 1,302 und b1 = 1,552. Im Test die Quadratformel verstehen, nicht die 205 Ω auswendig lernen.
Bauteile: CBT1 = 10 nF, CBT2 = 100 nF, RBT1, RBT2, RBT3, U2.

---

## 2 Bandpass-Hochpass – invertierend, 3 C, fg = 300 Hz

$$A_\infty=-\frac{C_1}{C_2},\qquad a_1=\frac{C_1+C_2+C_3}{R_1C_2C_3\omega_g},\qquad b_1=\frac{1}{R_1R_2C_2C_3\omega_g^2}$$

$$R_2=\frac{a_1}{b_1\omega_g(C_1+C_2+C_3)},\qquad R_1=\frac{1}{b_1\omega_g^2R_2C_2C_3}$$

| Schritt | Wert |
| --- | --- |
| C wählen (A∞ = −1) | C1 = C2 = C3 = 10 nF |
| R2 | 1,3022/(1,5515·2π·300·30 nF) = 14,84 kΩ → **14,7 kΩ** |
| R1 | 1/(1,5515·(2π·300)²·14,7 kΩ·10 nF·10 nF) = 123,4 kΩ → **121 kΩ** |

Bauteile: CBH1 = CBH2 = CBH3 = 10 nF, RBH1 = 14,7 kΩ, RBH2 = 121 kΩ, U2.
Der Bandpass ist die Kaskade: erst TP (29 kHz), dann HP (300 Hz). Beide invertieren, zusammen +1 (0 dB).

---

## 3 Addierer – invertierender Summierer

Knoten am −-Eingang (virtuelle Masse), +-Eingang an GND:

$$I_{s1}+I_{s2}+I_{s3}+I_{s4}=0\;\Rightarrow\;
U_{out}=-R_{s4}\left(\frac{U_{HP}}{R_{s1}}+\frac{U_{TP}}{R_{s2}}+\frac{U_{BP}}{R_{s3}}\right)$$

| Band | Gain | Rs |
| --- | --- | --- |
| Hochpass | 1 (0 dB) | 100 kΩ |
| Tiefpass | α = 1,9546 (+5,82 dB) | 195 kΩ (α·Rs4) |
| Bandpass | 1 (0 dB) | 100 kΩ |
| Rückkopplung | — | Rs4 = 100 kΩ |

Im Schaltplan heißen die Widerstände anders als im Bericht: **Rs1 (am UinTP) = 195 kΩ, Rs2 (am UinHP) = 100 kΩ, Rs3 (am UinBP) = 100 kΩ, Rs4 = 100 kΩ**. Elektrisch ist es korrekt.

---

## 4 Versorgung und OP

V2 = +15 V (Vcc), V3 = +15 V, umgekehrt angeschlossen → Vee = −15 V. GND_Europe ist globales Netz 0 und SPICE-Bezug. U1, U2, U3 sind TL072 (Dual-OPV).

---

## 5 Häufige Fehler

- Beim BP-Tiefpass C1 = C2 wählen → Wurzel wird negativ.
- Vorzeichen: BP hat zwei invertierende Stufen, der Summierer invertiert noch einmal.
- Rs am Summierer nicht mit dem Band-Gain skalieren → TP wäre um 5,8 dB falsch.
- V3 nicht umgedreht → Vee wäre +15 V statt −15 V.
- Bauteilnamen aus dem Bericht mit dem Schaltplan verwechseln (Rs1 ↔ Rs2).
