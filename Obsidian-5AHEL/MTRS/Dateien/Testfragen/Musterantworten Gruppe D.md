---
tags:
  - mtrs
  - mtrs/test
  - mtrs/testfragen
test: D
thema: Optische Sensoren · Leistungselektronik · AD/DA-Wandler
punkte: 50
---
# Musterantworten – Gruppe D

**Einleitung des Tests:** Talstation einer Tiroler Seilbahn. **Lichtschranken** mit Si-Photodioden erfassen die Kabinen, der Photostrom wird über einen **Impedanzverstärker** in Spannung gewandelt; für die Notbeleuchtung dienen **Photoelemente**. Alle Messwerte gehen über **ADW** an die Steuerung, der Hauptantrieb läuft über einen **Frequenzumrichter mit IGBT-Modulen**.
Dieser Bogen war **unbearbeitet** (keine Eintragungen) — hier die vollständigen Musterantworten.

## Aufgabe 1 – Multiple Choice (8 P)

| Nr. | Frage | Richtig | Begründung |
|---|---|---|---|
| 1 | Aussage über den Photowiderstand | **a) Er ist ein sperrschichtfreies Halbleiterbauelement.** | Kein pn-Übergang; er nutzt den inneren Photoeffekt (Photoleitung). |
| 2 | Wellenlängenbereich des menschlichen Auges | **b) ca. 400 … 800 nm** | 1 nm = $10^{-9}$ m; 40…80 nm wäre UV, 4…8 µm wäre IR. |
| 3 | Quantisierungsstufen eines 10-Bit-ADW | **d) 1024** | $2^{10} = 1024$ |
| 4 | Aussage über den TRIAC | **a) Er steuert Wechselströme in beiden Halbwellen (1. und 3. Quadrant).** | Zwei antiparallel integrierte Thyristoren, eine Gate-Elektrode. |

## Aufgabe 2 – Lückentext: Photoelement (8 P)

> Bei Photoelementen wird als Sensoreffekt der (1) **Sperrschicht-Photoeffekt** genutzt. Man unterscheidet drei Betriebsarten. Im (2) **Kurzschluss** fließt der gesamte Photostrom als Durchlassstrom im Photoelement zurück; die Spannung steigt mit der Beleuchtungsstärke an und wird nicht größer als ca. (3) **0,6 V**. Im (4) **Leerlauf** fließt der ganze Photostrom durch den Außenkreis; wegen $U = 0$ V kann dem Photoelement keine elektrische (5) **Leistung** entnommen werden. Im (6) **Normalbetrieb** wird ein Widerstand parallel geschaltet, dessen Wert so gewählt wird, dass die Leistung optimal ist. Der Betrieb mit einem (7) **Impedanzverstärker** verbessert die Nichtlinearität der Übertragungskennlinie. Die spektrale Empfindlichkeit liegt bei Silizium-Photoelementen bei ca. (8) **800 nm**.

> [!note] Logik dahinter
> Kurzschluss → Spannung ≈ 0, Strom vollständig; Leerlauf → Spannung maximal (0,6 V), Strom ≈ 0, also keine Leistung. Das Maximum liegt dazwischen (Normalbetrieb, MPP).

## Aufgabe 3 – Bildbeschriftung: PN-Photodiode im Betrieb (8 P)

| Nr. | Bezeichnung | Erklärung |
|---|---|---|
| 1 | **Einfallendes Licht** (Photonen) | erzeugt die Ladungsträgerpaare |
| 2 | **Anodenkontakt** (Metallkontakt auf der p-Schicht) | obere Kontaktierung |
| 3 | **Sperrspannung / Betriebsspannung** (Minus an der p-Seite) | Diode wird in Sperrrichtung betrieben |
| 4 | **p-Schicht** (dünne, dotierte Deckschicht) | lichtdurchlässig |
| 5 | **n-Schicht** (Substrat) | bildet mit p die Sperrschicht |
| 6 | **Kathodenkontakt** (Rückseitenkontakt) | untere Kontaktierung |
| 7 | **Elektron-Loch-Paar** (Ladungsträgerpaar in der Sperrschicht) | wird vom Feld getrennt |
| 8 | **Amperemeter** (Strommessung im Außenkreis) | misst den Photostrom |

## Aufgabe 4 – Rechenaufgabe (14 P)

### a) Impedanzverstärker, $I_P = 20\ \mu$A, $R_F = 100\ \text{k}\Omega$ (3 P)
$$U_A = I_P \cdot R_F = 20\ \mu\text{A} \cdot 100\ \text{k}\Omega = \mathbf{2{,}0\ \text{V}}$$

### b) 10-Bit-ADW, Bereich 0 … 2,5 V, $U_E = 2{,}0$ V (7 P)
- Stufen: $2^{10} = \mathbf{1024}$
- $\text{LSB} = \dfrac{2{,}5\ \text{V}}{1024} = \mathbf{2{,}44\ \text{mV}}$
- Digitalwert: $D = \dfrac{2{,}0}{2{,}5} \cdot 1024 = 819{,}2 \;\Rightarrow\; \mathbf{819_{10} = 333_{16}}$ (der Wandler rundet ab)

### c) Maximaler Quantisierungsfehler bei $U_E = 2{,}0$ V (2 P)
$$\Delta U = \pm \tfrac{1}{2}\,\text{LSB} = \pm 1{,}22\ \text{mV} \quad\Rightarrow\quad \frac{1{,}22\ \text{mV}}{2{,}0\ \text{V}} \approx \mathbf{0{,}06\ \%}$$

### d) Dual-Slope-ADW, $T_1 = 20$ ms, $U_{\text{ref}} = 2{,}5$ V, $U_E = 2{,}0$ V (2 P)
$$t_2 = T_1 \cdot \frac{U_E}{U_{\text{ref}}} = 20\ \text{ms} \cdot \frac{2{,}0}{2{,}5} = \mathbf{16\ \text{ms}}$$

## Aufgabe 5 – Offene Begründungsfrage (12 P)

**Situation:** Kabinen mit ca. 6 m/s, Lichtschranken im Freien (Sonne, Schnee, −25 °C). Ein Techniker will aus Kostengründen **Photowiderstände statt PIN-Photodioden** einsetzen.

**Musterantwort — Vorschlag ablehnen (Stichworte):**

- **Prinzip:** Photowiderstand = Photoleitung, langsam, nichtlinear, stark temperaturabhängig; PIN-Diode im Sperrbetrieb **linear**, ns–µs, Photostrom ∝ Licht.
- **Tempo:** 6 m/s → nur wenige ms im Strahl; Photowiderstand 10–100 ms (Trägheit, Nachleuchten) → löst zu spät oder gar nicht aus; PIN-Diode sicher.
- **Im Freien:** Photowiderstand driftet (Temperatur, Dunkelwiderstand), feuchteempfindlich, altert; PIN dicht, temperaturstabil, für −25 °C geeignet; Ausfallkosten > Preisvorteil.
- **Gegenargument:** Photowiderstand billig, spannungsspitzenrobust, keine Verstärkerelektronik → für reine Helligkeitsmessung ok, für **Sicherheits-Lichtschranke** nicht.
- **Sonnenlicht:** **moduliertes (gepulstes) Licht** + **Synchrondemodulation**; **Schmalband-/IR-Filter**; Blendenrohr/Sonnenblende; saubere Justage.

**Fazit:** **PIN-Photodiode** bleibt richtig; Kostenvorteil wiegt Nachteile bei Tempo, Temperatur und Zuverlässigkeit nicht auf.

## Quellen (Testfotos)

- [[5aHel - 2026-12-01 14.34.23 (16).jpg]] — Seite 1
- [[5aHel - 2026-12-01 14.34.23 (17).jpg]] — Seite 2
- [[5aHel - 2026-12-01 14.34.23 (18).jpg]] — Seite 3
- [[5aHel - 2026-12-01 14.34.23 (19).jpg]] — Seite 4

## Verwandt

- [[1. Test]]
- [[Musterantworten Gruppe A]] · [[Musterantworten Gruppe B]] · [[Musterantworten Gruppe C]] · [[Musterantworten Gruppe E]]
