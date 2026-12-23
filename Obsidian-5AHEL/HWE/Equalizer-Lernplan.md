---
tags:
  - hwe
  - equalizer
  - lernplan
---

# Equalizer – Lernplan für den Test (25 min)

**Samuel Fronthaler · 5AHEL · 23.12.2026**

3-Band-Equalizer nach Tschebyscheff 1 dB, **fgu = 300 Hz**, **fgo = 29 kHz**, aufgebaut und simuliert in KiCad 10.

| Thema | Note |
| --- | --- |
| Schaltung, Formeln, Bauteile | [[Equalizer-Schaltung]], [[Equalizer-Bandpass-Addierer]] |
| Schaltplan in KiCad aufbauen | [[Equalizer-KiCad-Schaltplan]] |
| KiCad-Simulation und Messwerte | [[Equalizer-Simulation]] |
| Fachnotiz | [[HWE]] |

---

## 1 Aufgabenstellung in einem Satz

Tiefpass 2. Ordnung (OPV, nicht invertierend, 300 Hz), Hochpass 2. Ordnung (passiv RLC, 29 kHz) und Bandpass (Tiefpass + Hochpass, je 2. Ordnung, OPV invertierend) werden addiert. Alle Filter sind Tschebyscheff 1 dB.

```mermaid
flowchart LR
  IN["Uin"] --> TP["Tiefpass<br/>2. Ord., Sallen-Key<br/>300 Hz, +5,82 dB"]
  IN --> HP["Hochpass<br/>2. Ord., RLC passiv<br/>29 kHz, 0 dB"]
  IN --> BP["Bandpass<br/>TP 29 kHz + HP 300 Hz<br/>0 dB"]
  TP --> SUM["Addierer<br/>U3, invertierend<br/>Rs1–Rs4"]
  HP --> SUM
  BP --> SUM
  SUM --> OUT["UoutSum"]
```

---

## 2 Was in 25 Minuten gefragt wird

| Stufe | Was du zeigen musst | Kernformel / Ergebnis | Zeit |
| --- | --- | --- | --- |
| Gemeinsam | Normalform, P = p/ωg, Koeffizienten | a1 = 1,3022; b1 = 1,5515 (Tschebyscheff 1 dB, 2. Ord.) | 2 min |
| Tiefpass | Koeffizientenvergleich, R und α | R = √b1/(2πfg·C) = 6,61 kΩ; α = 3 − a1/√b1 = 1,9546 (+5,82 dB) | 6 min |
| Hochpass | RLC-Übertragungsfunktion, L und R | L = 1/(b1·ωgo²·C) = 1,94 mH; R = a1·ωgo·L = 460 Ω | 4 min |
| Bandpass TP | C2/C1 ≥ 7,32, R2 aus quadratischer Gleichung | R2 = R1 = 172 Ω; R3 ≈ 271 Ω | 6 min |
| Bandpass HP | R2, R1 bei drei gleichen C | R2 = 14,84 kΩ → 14,7 k; R1 = 123,4 kΩ → 121 k | 4 min |
| Addierer | Knotenpunkt, Gains zusammenführen | Rs4 = 100 kΩ; Rs(TP) = 195 kΩ; Rs(HP) = Rs(BP) = 100 kΩ | 3 min |
| Simulation | AC-Sweep einstellen, −3 dB ablesen | `.ac dec 100 100 100k`; Kurven vergleichen | 2 min |

Die Zeiten sind ein Vorschlag. Rechne zuerst die Stufe, die du sicher kannst, und schreibe die Formel an, bevor du einsetzt.

---

## 3 Die zehn Dinge, die sitzen müssen

1. **Normalform:** A(P) = A0 / (1 + a1·P + b1·P²), mit P = p/ωg und p = jω. Beim Hochpass steht 1/P.
2. **Koeffizienten 2. Ordnung, Tschebyscheff 1 dB:** a1 = 1,3022, b1 = 1,5515. Damit ist a1/√b1 = 1,0454.
3. **Tiefpass (Sallen-Key, nicht invertierend):** A0 = α, a1 = ωg·R·C·(3 − α), b1 = (ωg·R·C)². Daraus R = √b1/(2πfg·C) und α = 3 − a1/√b1.
4. **Innere Verstärkung:** α = 1 + R3/R4. Mit R4 = 10 kΩ wird R3 = 9,5 kΩ.
5. **Hochpass (RLC passiv):** Reihe C und R, L gegen Masse; Ausgang über L. a1 = R/(ωgo·L), b1 = 1/(ωgo²·L·C).
6. **Bandpass = TP + HP kaskadiert.** TP bei 29 kHz, HP bei 300 Hz. Beide Stufen invertieren → zweimal −1 = +1.
7. **BP-Tiefpass:** C1 ≠ C2 nötig; Bedingung C2/C1 ≥ 4·b1·(1 − A0)/a1² = 7,32. Gewählt: C1 = 10 nF, C2 = 100 nF.
8. **Addierer:** Uout = −(Rs4/Rs1·UHP + Rs4/Rs2·UTP + Rs4/Rs3·UBP). Jeder Eingangswiderstand wird mit dem Band-Gain skaliert, damit alle Bänder bei 1 landen.
9. **dB:** 20·log10(|A|). −3 dB = Faktor 1/√2 = 0,707. α = 1,9546 sind +5,82 dB; am Tiefpass bei fgu also +2,82 dB.
10. **Versorgung:** Vcc = +15 V, Vee = −15 V, Bezug 0 V (`GND_Europe`). TL072 ist ein Dual-OPV (2 Stufen pro Gehäuse).

---

## 4 Typische Fragen und kurze Antworten

| Frage | Antwort |
| --- | --- |
| Warum Tschebyscheff und nicht Butterworth? | Tschebyscheff 1 dB hat steilere Flanken bei gleicher Ordnung. Preis: 1 dB Welligkeit im Durchlassbereich. |
| Warum Sallen-Key für den Tiefpass? | 2. Ordnung mit zwei R und zwei C, nicht invertierend, Gain α über R3/R4 frei einstellbar. |
| Warum RLC passiv für den Hochpass? | Nur ein L und ein C, kein OPV nötig; bei 29 kHz ist 1,94 mH noch praktikabel. |
| Warum ist C2 größer als C1 im BP-Tiefpass? | Sonst wird die Diskriminante negativ. Mit A0 = −1 braucht man C2/C1 ≥ 7,32. |
| Warum invertierender Addierer? | Ein OPV summiert alle drei Bänder, stellt den Pegel ein und invertiert einmal. |
| Warum Rs4 = 100 kΩ? | Groß genug, um den passiven RLC-Hochpass nicht zu belasten. |
| Warum TL072? | JFET-Eingang, rauscharm, Dual-OPV im DIP-8, ±15 V. |
| Warum weicht die Simulation ab? | C2/C1 = 10 statt 7,32 (1,5 dB Welligkeit) und Überlappung der Bänder am Summierer. |

---

## 5 Ablauf im Test

1. Blockschaltbild und Grenzfrequenzen hinschreiben.
2. Normalform und a1, b1 notieren.
3. Pro Stufe: Übertragungsfunktion → Koeffizientenvergleich → C wählen → R rechnen → E-Reihe runden.
4. Addierer: Gains prüfen, Rs rechnen.
5. Simulation: Kommando, Kurve, Soll/Ist-Vergleich, Abweichung erklären.
6. Einheiten prüfen: Ω, F, H, Hz, rad/s. 2π nicht vergessen.

---

## 6 Quellen und Dateien

| Datei | Inhalt |
| --- | --- |
| `Obsidian-5AHEL/HWE/Dateien/Equalizer-KiCad.docx` | Bericht mit Rechnung, Simulation, Auswertung |
| `Obsidian-5AHEL/HWE/Dateien/Equalizer-Altium.docx` | gleicher Bericht, Altium-Bilder |
| `Obsidian-5AHEL/HWE/Dateien/Aktive Filter.pdf` | Skript, Gleichungen 2.6.x |
| `Obsidian-5AHEL/HWE/Dateien/Filterkoeffiziententabelle.pdf` | a1, b1 für Tschebyscheff |
| `HWE/Equalizer/` | KiCad-10-Projekt: 5 Schaltpläne, `.wbk`, ERC-Bericht |

Alle Zahlen sind aus dem Bericht und den `.kicad_sch`-Dateien geprüft (Stand 23.12.2026). Offene Punkte stehen in [[Equalizer-Schaltung]] und [[Equalizer-Simulation]].
