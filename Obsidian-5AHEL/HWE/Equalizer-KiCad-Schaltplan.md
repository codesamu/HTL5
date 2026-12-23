---
tags:
  - hwe
  - equalizer
  - kicad
  - schaltplan
---

# Equalizer – Schaltplan in KiCad aufbauen

**Samuel Fronthaler · 5AHEL · 23.12.2026**

Übersicht: [[Equalizer-Lernplan]] · Formeln/Bauteile: [[Equalizer-Schaltung]] · Simulation: [[Equalizer-Simulation]] · Fachnotiz: [[HWE]]

---

## 1 Projektstruktur

`HWE/Equalizer/Equalizer.kicad_pro` ist ein hierarchisches KiCad-10-Projekt mit fünf Schaltplänen:

| Datei | Rolle | Schnittstellen |
| --- | --- | --- |
| `Equalizer.kicad_sch` | Root: Quellen, Versorgung, Blätter | global `Uin`, `Vcc`, `Vee`; lokal `UoutSum` |
| `HochPass.kicad_sch` | passiver RLC-Hochpass | `Uin` → `UoutHP` |
| `TiefPass.kicad_sch` | Sallen-Key-Tiefpass | `Uin` → `UoutTP` |
| `BandPass.kicad_sch` | TP + HP kaskadiert (U2) | `Uin` → `UoutBP` |
| `Sum.kicad_sch` | invertierender Addierer (U3) | `UinHP`, `UinTP`, `UinBP` → `Uout` |

Bibliotheken: Symbole `PCM_InHouse_Libary`, Footprints `PCM_InHouse_Libary_Footprints`. Fehlen sie, stehen die Bauteile ohne Modell da. `GND_Europe` ist globales Netz 0 und SPICE-Bezug.

---

## 2 Schritte

1. Projekt in KiCad 10 öffnen.
2. Root zeichnen: VSIN V1 als Eingang (Uin), VDC V2 = +15 V (Vcc), VDC V3 = 15 V umgekehrt angeschlossen (Vee = −15 V), GND_Europe. Globale Labels `Uin`, `Vcc`, `Vee` setzen.
3. Vier hierarchische Blätter anlegen: `HochPass`, `TiefPass`, `BandPass`, `Sum` mit den Dateinamen. Sheet-Pins anlegen: `UoutHP`, `UoutTP`, `UoutBP` (Ausgänge) und `UinHP`, `UinTP`, `UinBP`, `Uout`.
4. Jede Unterseite: globale Labels `Uin`, `Vcc`, `Vee`; genau ein hierarchisches Ausgangslabel mit demselben Namen wie der Sheet-Pin. Hierarchische Namen müssen exakt übereinstimmen, sonst ist das Netz offen.
5. Bauteile setzen: R, C, L, TL072. Werte als Value eintragen. TL072: Unit 1 = erster OPV, Unit 2 = zweiter OPV, Unit 3 = Versorgung (Pin 4 = V−, Pin 8 = V+). Beide OPV-Hälften und die Versorgungseinheit platzieren.
6. Bauteile nach [[Equalizer-Schaltung]] verdrahten: Uin → Stufe → Ausgangslabel; Versorgungspins an Vcc/Vee, Bezug an GND_Europe.
7. Simulationseigenschaften setzen (siehe [[Equalizer-Simulation]]): Sim.Device, Sim.Pins, Sim.Name, Sim.Library.
8. ERC ausführen und Fehler beheben.

---

## 3 ERC und bekannte Punkte im Projekt

Der vorhandene Bericht `Equalizer-erc.json` ist vom 25.11.2026 und meldet 12 Punkte. Er kann älter sein als der aktuelle Schaltplan, deshalb vor Abgabe neu prüfen.

| Meldung | Bedeutung | Lösung |
| --- | --- | --- |
| Power output und Power output verbunden (V2/V3 an GND) | Beide Quellen treiben denselben Massepunkt | `PWR_FLAG` oder Quelle anpassen |
| Pin not connected (z. B. Uout-Sheet-Pin, OPV-Eingang) | Leitung fehlt oder endet nicht am Pin | Verdrahten, Blatt-Pin anschließen |
| Unplaced units [B] bei U1/U3 | Zweite OPV-Hälfte fehlt | Unit 2 platzieren (Eingänge auf ein festes Potenzial oder in die Schaltung) |
| Input pin not driven | Kein treibender Ausgang am Eingang | Rückkopplung/Masse prüfen |
| Unconnected wire endpoint | Draht endet frei | Endpunkt verbinden oder Draht löschen |

---

## 4 Häufige Fehler beim Zeichnen

- Hierarchisches Label heißt anders als der Sheet-Pin → Netz getrennt.
- `GND_Europe` fehlt oder ist nicht als Power-Symbol platziert → ngspice findet keine Masse.
- V3 nicht umgedreht → Vee wäre +15 V statt −15 V.
- TL072 nur einmal platziert → zweite Hälfte fehlt im Schaltplan und im Modell.
- Werte als Textnotiz statt als Value → Simulation rechnet mit dem Bibliothekswert.
- C2/C1 im BP-Tiefpass vertauscht → Übertragungsfunktion stimmt nicht mehr.
- Summierer-Eingänge vertauscht (TP braucht 195 kΩ, HP/BP 100 kΩ) → Pegel stimmt nicht.
