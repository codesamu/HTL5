---
tags:
  - hwe
  - equalizer
  - kicad
  - simulation
---

# Equalizer – KiCad-Simulation und Messwerte

**Samuel Fronthaler · 5AHEL · 23.12.2026**

Übersicht: [[Equalizer-Lernplan]] · Schaltung: [[Equalizer-Schaltung]] · Fachnotiz: [[HWE]]

Alle Werte geprüft am 23.12.2026 in `HWE/Equalizer/` (`.wbk`, `.kicad_sch`) und im Bericht `Equalizer-KiCad.docx`.

---

## 1 Aufbau der Simulation

| Teil | Einstellung im Projekt |
| --- | --- |
| Simulator | KiCad 10, ngspice, Bedienfeld „Simulation“ |
| Analyse | AC Sweep über `.wbk`: `.ac dec 100 100 100k` |
| Quelle | V1 = VSIN, `Sim.Params dc=0 ampl=1 f=1k ac=1` → 1 V AC, 0 dB |
| Versorgung | V2 = 15 V (Vcc), V3 = 15 V umgekehrt (Vee = −15 V) |
| OPV | TL072, `Sim.Device SUBCKT`, `Sim.Name TL072_dual`, `Sim.Library ${KICAD10_3RD_PARTY}/symbols/local_inhouse-libary/spice/TL072_dual.lib` |
| Masse | `GND_Europe`, globales Netz `0` = SPICE-Bezug |
| Gespeicherte Kurven | `V(/BandPass/UoutBP)`, `V(/HochPass/UoutHP)`, `V(/Sum/UinTP)`, `V(/UoutSum)` (Gain, dB) |
| Weitere Kommandos im `.wbk` | `.kicad adjustpaths`, `.save all`, `.probe alli`, `.probe allp` |

Der Pfad der TL072-Bibliothek braucht die Schule-Installation (`KICAD10_3RD_PARTY`). Fehlt die Bibliothek, benutzt man für eine Übungssimulation ein Ersatzmodell (z. B. `kicad_builtin_opamp`), nicht das Bauteil ohne Modell.

---

## 2 Schritte in KiCad

1. Projekt öffnen, Schaltplan wie in [[Equalizer-Schaltung]] aufbauen.
2. Bei allen Bauteilen die Simulationseigenschaften prüfen (Inspector → Simulation): R hat `Sim.Device R`, C `C`, L `L`; VSIN hat `ac=1`; VDC hat den DC-Wert; TL072 hat die Subckt-Daten.
3. Simulator öffnen: Analyse „AC“, Kommando `.ac dec 100 100 100k` eintragen (100 Punkte/Dekade, 100 Hz bis 100 kHz).
4. Signale hinzufügen: Blatt-Ausgänge `UoutHP`, `UoutTP`, `UoutBP` und `UoutSum`. Die Namen im Simulator können wie im `.wbk` mit Blattpfad heißen (`/HochPass/UoutHP`, `/Sum/UinTP`). Im Signal-Dialog nachsehen, nicht raten.
5. „Run“ starten. Gain-Kurve (dB) und Phase anzeigen.
6. Cursor setzen und die −3-dB-Punkte, die Welligkeit und die Punkte bei 300 Hz und 29 kHz ablesen.
7. Messwerte mit Soll vergleichen und die Abweichung begründen.

Kurz zum Merken: **AC-Sweep ist eine Frequenzgangmessung.** Der Pegel bei einer Frequenz ist `20·log10(|Uout/Uin|)` in dB. Eine −3-dB-Grenzfrequenz liegt 3 dB unter dem Durchlasspegel, nicht bei 0 dB.

---

## 3 Soll und Ist aus dem Bericht

| Stufe | Soll | Simulation | Abweichung / Grund |
| --- | --- | --- | --- |
| Tiefpass | fgu 300 Hz, +5,82 dB, 1,0 dB Welligkeit | 300 Hz, +5,77 dB, ca. 1 dB; bei fgu +2,77 dB | Rundung |
| Hochpass | fgo 29 kHz, 0 dB, 1,0 dB Welligkeit | 29 kHz, 0 dB, −3,01 dB bei fgu; Welligkeit 1 dB (52 kHz) | Rundung |
| Bandpass-TP | fgo 29 kHz, 0 dB, 1,0 dB Welligkeit | 29 kHz, 0 dB, −2,25 dB; Welligkeit 1,5 dB | C2/C1 = 10 statt 7,32 |
| Bandpass-HP | fgu 300 Hz, 0 dB, 1,0 dB Welligkeit | 300 Hz, 0 dB, −3,15 dB; Welligkeit 1,0 dB | Rundung |
| Bandpass gesamt | 300 Hz … 29 kHz, 0 dB, 28,7 kHz breit | −3,16 dB bei 300 Hz, −2,21 dB bei 29 kHz; Welligkeit 1,0–1,5 dB | Überlagerung/Kaskade |
| Summe (Addierer) | 0 dB, −3 dB an beiden Grenzen | ca. 0 dB; −5,23 dB bei 300 Hz, −3,75 dB bei 29 kHz | Überlappung der Bänder am Summierer |

Zusätzliche Cursorwerte aus dem Bericht: Kreuzung Bandpass/Tiefpass bei 369 Hz, −601 mdB; Kreuzung Bandpass/Hochpass bei 29,8 kHz, −2,61 dB.

**Die zwei Abweichungen, die man erklären können muss:**

1. **Bandpass-Tiefpass hat 1,5 dB statt 1,0 dB Welligkeit.** Das gewählte C2/C1-Verhältnis ist 10, das Minimum für reelle Widerstände ist 7,32. Der Bericht schiebt es darauf; der größere Teil kommt von den Bauteilwerten (siehe Achtung in [[Equalizer-Schaltung]]).
2. **Die Summenkurve bricht an beiden Grenzfrequenzen ein (−5,23 dB / −3,75 dB).** Bei 300 Hz und 29 kHz überlappen sich zwei Bänder, und sie kommen mit unterschiedlicher Phase am Summierer an. Die Addition löscht einen Teil aus. Das ist kein Rechenfehler, sondern eine Eigenschaft der parallelen Summierung.

---

## 4 Wenn die Simulation nicht läuft

| Symptom | Ursache / Lösung |
| --- | --- |
| „Simulation model issue“ | TL072 hat kein Modell oder der Pfad `Sim.Library` stimmt nicht. Modellpfad setzen oder Ersatz-OPV verwenden. |
| Kurve ist flach oder fehlt | Quelle hat kein `ac=1`, oder falsches Signal/Blattpfad gewählt. |
| Alle Kurven 0 dB | Messpunkt ist am Eingang statt am Ausgang; `Uin` vs. `Uout…` prüfen. |
| Masse-Fehler in ngspice | `GND_Europe` muss als globales Netz 0 verbunden sein. |
| OPV-Ausgang „offen“ | Nur eine OPV-Hälfte platziert; die zweite Hälfte (Unit 2) und die Versorgung (Unit 3) müssen für ERC und Modell passen. |
| ERC-Fehler | Vorhandenes `Equalizer-erc.json` ist ein älterer Stand (12 Meldungen). ERC neu ausführen und offene Pins beheben. |
| Simulation zu langsam | Frequenzbereich verkleinern oder `.ac dec 50 100 100k` testen; für den Test reicht das vorgegebene Kommando. |

---

## 5 Prüfungs-Checkliste Simulation

- [ ] Analyseart nennen: AC-Sweep (Frequenzgang), Kommando `.ac dec 100 100 100k`.
- [ ] AC-Quelle: `ac=1`, damit 1 V ≙ 0 dB.
- [ ] Beschriftung der Kurven: Gain in dB, nicht Spannung in V.
- [ ] −3 dB relativ zum Durchlasspegel ablesen.
- [ ] Soll/Ist-Tabelle mit Grenzfrequenz, Grundverstärkung, Pegel bei fgu/fgo, Welligkeit.
- [ ] Abweichung mit einem Satz begründen: Bauteiltoleranz/Rundung, C-Verhältnis, Überlappung am Addierer.
- [ ] Bezug auf die Schaltung herstellen: Jede Kurve gehört zu einer Stufe aus [[Equalizer-Schaltung]].
