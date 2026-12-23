---
tags:
  - hwe
  - equalizer
  - schaltung
---

# Equalizer – Grundlagen, Tiefpass, Hochpass

**Samuel Fronthaler · 5AHEL · 23.12.2026**

Übersicht: [[Equalizer-Lernplan]] · Bandpass und Addierer: [[Equalizer-Bandpass-Addierer]] · KiCad-Schaltplan: [[Equalizer-KiCad-Schaltplan]] · Simulation: [[Equalizer-Simulation]] · Fachnotiz: [[HWE]]

---

## 1 Gemeinsame Grundlagen

Normalform 2. Ordnung mit P = p/ωg, p = jω, ωg = 2π·fg:

$$A(P)=\frac{A_0}{1+a_1P+b_1P^2}\qquad\text{Tiefpass}\qquad
A(P)=\frac{A_\infty}{1+a_1/P+b_1/P^2}\qquad\text{Hochpass}$$

Tschebyscheff 1 dB, 2. Ordnung (aus `Filterkoeffiziententabelle.pdf`):

| Koeffizient | Wert |
| --- | --- |
| a1 | 1,3022 |
| b1 | 1,5515 |
| a1 / √b1 | 1,04545 |
| 4·b1·(1 − A0) / a1² für A0 = −1 | 7,32 |

dB: 20·log10(|A|). −3 dB entsprechen 1/√2. 1,9546 entsprechen +5,82 dB.

---

## 2 Tiefpass – Sallen-Key, nicht invertierend, fg = 300 Hz

$$A(P)=\frac{\alpha}{1+\omega_gRC(3-\alpha)P+(\omega_gRC)^2P^2}$$

Koeffizientenvergleich mit R1 = R2 = R, C1 = C2 = C:

$$A_0=\alpha,\quad a_1=\omega_gRC(3-\alpha),\quad b_1=(\omega_gRC)^2$$

$$R=\frac{\sqrt{b_1}}{2\pi f_g C},\qquad \alpha=3-\frac{a_1}{\sqrt{b_1}}$$

| Schritt | Wert |
| --- | --- |
| C annehmen | 100 nF |
| R rechnen | 1,2456/(2π·300·100 nF) = **6,61 kΩ → 6,6 kΩ** |
| α rechnen | 3 − 1,3022/1,2456 = **1,9546** (+5,82 dB) |
| R3/R4 | α − 1 = 0,9546 |
| R4 annehmen | 10 kΩ → **R3 = 9,5 kΩ** |

Bauteile: RT1 = RT2 = 6,6 kΩ, CT1 = CT2 = 100 nF, RT3 = 9,5 kΩ, RT4 = 10 kΩ, U1 (TL072).
Aufbau: Uin → RT1 → Knoten A; CT2 von A nach UoutTP; RT2 von A zum +-Eingang; CT1 vom +-Eingang nach GND; −-Eingang über RT4 nach GND und über RT3 nach UoutTP.

---

## 3 Hochpass – passives RLC, fg = 29 kHz

$$A(P)=\frac{1}{1+\frac{R}{\omega_{go}L}\cdot\frac1P+\frac{1}{\omega_{go}^2LC}\cdot\frac1P^2}$$

$$a_1=\frac{R}{\omega_{go}L},\qquad b_1=\frac{1}{\omega_{go}^2LC}$$

$$L=\frac{1}{b_1\,\omega_{go}^2\,C},\qquad R=a_1\,\omega_{go}\,L$$

| Schritt | Wert |
| --- | --- |
| C annehmen | 10 nF |
| L rechnen | 1/(1,5515·(2π·29 kHz)²·10 nF) = **1,94 mH** |
| R rechnen | 1,3022·2π·29 kHz·1,94 mH = **460 Ω** |

Bauteile: CH1 = 10 nF, LH1 = 1,94 mH, RH1 = 460 Ω.
Aufbau: Uin → CH1 → RH1 → UoutHP; LH1 von UoutHP nach GND. Ausgang über L, daher A∞ = 1 (0 dB).
Achtung: 1,94 mH ist kein Normwert. Die Dämpfung hängt direkt an R/L.

---

## 4 Häufige Rechenfehler

- Bei α die Wurzel vergessen: Richtig ist α = 3 − a1/√b1, nicht 3 − a1/b1.
- 2π in ωg vergessen oder Hz mit rad/s mischen.
- Beim Hochpass L und C vertauschen: b1 = 1/(ωgo²·L·C).
- E-Reihe runden und dann nicht prüfen, ob der Wert noch in der Toleranz liegt.
- Aufbau und ERC: siehe [[Equalizer-KiCad-Schaltplan]].
