---
tags:
  - mtrs/test-1
  - mtrs/leistungselektronik
---
Zusammenfassung von `Dateien/00_bauelemente-leistungselektronik.pptx` (Philipp Eibl).
Thema: systematische Analyse von **MOSFET, IGBT, Triac, Diac** — Schaltzeichen, Ersatzschaltbild, Halbleiterstruktur, Modulaufbau.

## 1. Klassifizierung der Feldeffekttransistoren

- **JFET (Sperrschicht-FET):** Steuerung über eine in **Sperrichtung** betriebene p-n-Sperrschicht.
- **MOSFET (Isolier-Gate-FET):** Gate durch hochisolierendes Oxid (SiO₂) **galvanisch** vom Kanal getrennt.
- **Kanaltyp:** N-Kanal → Elektronen als Mehrheitsladungsträger (höhere Beweglichkeit); P-Kanal → Defektelektronen (Löcher).
- **Betriebsart:**
  - *selbstsperrend* (Enhancement/Anreicherung): **kein** Kanal bei $U_{GS} = 0$ V
  - *selbstleitend* (Depletion/Verarmung): leitender Kanal bereits bei $U_{GS} = 0$ V

→ Vier Kombinationen: N/P × selbstsperrend/selbstleitend (Kennlinienfeld unterscheidet sie).

## 2. IGBT — Aufbau und Eigenschaften

- **Anschlüsse:** Gate (G), Kollektor (C), Emitter (E).
- **Spannungsgesteuert** wie MOSFET: Ansteuerung nahezu leistungslos über das isolierte Gate ($U_{GE}$).
- **Hohe Strom-/Spannungsfestigkeit:** injizierte Minderheitsladungsträger im Durchlassfall senken den Durchlasswiderstand stark ab (Bipolartransistor-Effekt).
- **Anwendungen:** Frequenzumrichter, EV-Inverter, USV, Wind-/Solarinverter.

### Inneres Ersatzschaltbild
- **MOSFET-Steuerstufe** (N-Kanal) übernimmt die Gate-Ansteuerung.
- **Bipolartransistor-Leistungsstufe:** Treiber-MOSFET speist den Basisstrom eines **PNP**-Leistungstransistors (Großteil des Laststroms).
- **Parasitärer NPN** entsteht durch den Schichtaufbau → mit dem PNP eine **Vierschicht-Thyristorstruktur**.
- **$R_S$** überbrückt die Basis-Emitter-Strecke des parasitären NPN. Zu hohe Ströme → **Latch-Up** (Verlust der Steuerbarkeit).

### Vertikaler Schichtaufbau $p^+\text{-}n^-\text{-}p\text{-}n^+$
| Schicht | Funktion |
|---|---|
| $p^+$-Substrat (Anode/Kollektor) | injiziert Löcher in die Driftzone |
| $n^-$-Driftzone | dick, schwach dotiert → nimmt die **Sperrspannung** auf |
| p-Wannen (Body) | enthalten die $n^+$-Source-Bereiche; hier bildet sich der Inversionskanal |
| Polysilizium-Gate + SiO₂ | steuert die Kanalbildung leistungslos über das E-Feld |

## 3. Thermischer Aufbau und Modulkomponenten

- **Halbleiter-Chips** (IGBT + Freilaufdiode) über **Bonddrähte** kontaktiert.
- **DBC-Substrat** (Direct Copper Bonding): Keramik (Al₂O₃/AlN) beidseitig mit Kupfer → Isolation bei hoher Wärmeleitfähigkeit.
- **Kupfer-Bodenplatte (Baseplate):** Wärmespreizer und mechanische Basis.
- **Wärmeleitpaste + Kühlkörper:** gleicht Mikrorauigkeiten aus.

## 4. Elektrische Sicherheit im Modul

- **62-mm-Halbbrücken-Standardgehäuse:** IGBT-Schalter mit **antiparallelen Freilaufdioden**.
- **Luftstrecke (clearance):** kürzester Abstand zwischen zwei Potenzialen **durch die Luft** → verhindert Überschläge.
- **Kriechstrecke (creepage):** kürzester Pfad **entlang der Isolierstoffoberfläche** → verhindert Kriechströme (Verschmutzung).
- Hersteller bemaßen kritische Strecken (a, b, c …) nach **IEC 60664-1**.

## 5. Diac und Triac (Kurzform)

- **Diac:** 3-Schicht-Diode (P-N-P), **kein Steueranschluss**, schaltet bei Überschreiten der **Breakover-Spannung** bidirektional niederohmig → Zündelement für Triacs.
- **Triac:** zwei **antiparallele Thyristoren mit gemeinsamem Gate**, steuert Wechselstrom in beiden Halbwellen (1. und 3. Quadrant), Zündung mit positiven **oder** negativen Gate-Impulsen.

## 6. MOSFET vs. IGBT

| Kriterium | Leistungs-MOSFET | IGBT |
|---|---|---|
| Anschlüsse | Gate, Drain, Source | Gate, Kollektor, Emitter |
| Steuerung | spannungsgesteuert (unipolar) | spannungsgesteuert (bipolarer Leistungsteil) |
| Spannungsbereich | niedrig–mittel (< 600 V) | mittel–sehr hoch (600 V … 6,5 kV) |
| Schaltfrequenz | sehr hoch (> 100 kHz … MHz) | mittel–hoch (bis ca. 50–100 kHz) |
| Durchlassverluste | steigen **quadratisch** mit der Sperrspannung ($R_{DS(on)}$) | gering bei hohen Spannungen ($U_{CE(sat)}$ konstant) |

**Merksatz:** MOSFET = schnelle, niedrige Spannung; IGBT = hohe Spannung, mittlere Frequenz.
