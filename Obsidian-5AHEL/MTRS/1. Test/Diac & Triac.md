---
tags:
  - mtrs/test-1
  - mtrs/leistungselektronik
---
Zusammenfassung von `Dateien/15_Diac_Triac_MTRS.pdf` (13 Folien, Ing. Philipp Eibl).
Wechselstromsteller: Diac, Triac, Dimmer mit Phasenanschnitt.
**Vorwissen:** Diode (PN-Übergang), Thyristor (Zündung über Gate, Haltestrom, Löschen im Stromnulldurchgang), Effektivwert einer Sinusspannung.

## 1. Diac

**DIAC = DIode for Alternating Current**

- Zweipoliges Halbleiterbauelement **ohne Steueranschluss**
- Anschlüsse **A1 und A2 gleichwertig** → keine Polung
- Schaltet in **beide** Stromrichtungen gleich (symmetrisch)
- Schaltzeichen: zwei gegensinnige Dreiecke zwischen zwei Balken
- Aufbau: **P-N-P**, symmetrisch → gleiches Verhalten bei beiden Polaritäten

### Kennlinie
| Größe | Wert |
|---|---|
| Kippspannung $U_{BO}$ | ca. 32 V (DB3: 28…36 V) |
| Rückschlagspannung $\Delta U$ | ≥ 5 V |
| Sperrstrom unterhalb $U_{BO}$ | µA-Bereich |

- Unterhalb $U_{BO}$: sperrt.
- Bei $U_{BO}$: **Durchkippen**, Spannung fällt um $\Delta U$, Strom steigt steil → **negativer differentieller Widerstand**.
- Kennlinie **punktsymmetrisch**.

## 2. Triac

**TRIAC = TRIode for Alternating Current**

- Drei Anschlüsse: **A1, A2** (Hauptanschlüsse) und **Gate G**
- Steuerbarer Schalter für Wechselstrom; Gate-Strom wird **immer auf A1** bezogen
- Ersatzbild: **zwei antiparallele Thyristoren mit gemeinsamem Gate** — je einer leitet pro Halbwelle

### Kennlinie
- Ohne Gate-Strom: blockiert bis $U_{BO}$
- Mit Gate-Strom: Zündung bei viel kleinerer Spannung
- Nach Zündung: Durchlassspannung $U_T \approx 1\ldots1{,}7$ V
- Leitend bis $I < I_H$ (Haltestrom) → Löschen im **Nulldurchgang**
- Gleiches Verhalten im I. und III. Quadranten

### Zündquadranten (Polarität bezogen auf A1)
| Quadrant | Polarität | Verhalten |
|---|---|---|
| I | A2 + / G + | empfindlich |
| II | A2 + / G − | empfindlich |
| III | A2 − / G − | empfindlich |
| IV | A2 − / G + | **unempfindlich → vermeiden** |

Mit **Diac-Zündung** wird nur in Quadrant **I** (positive Halbwelle) und **III** (negative Halbwelle) gezündet.

### Kenngrößen (Beispiel BT136-600)
| Größe | Bedeutung | Wert |
|---|---|---|
| $U_{DRM}$ | max. periodische Sperrspannung | 600 V |
| $I_{T(RMS)}$ | max. Effektivstrom | 4 A |
| $I_{TSM}$ | Stoßstrom (eine Halbwelle) | 25 A |
| $I_{GT}$ | Gate-Zündstrom (I–III) | ≤ 35 mA |
| $I_H$ | Haltestrom | ≤ 15 mA |
| $U_T$ | Durchlassspannung | ≤ 1,7 V |

## 3. Dimmer mit Phasenanschnitt

1. **Laden** – $C$ lädt sich über $R_1$ und Poti $P$ mit der Netzspannung auf
2. **Zünden** – $u_C$ erreicht Kippspannung (≈ 32 V) → Diac schaltet durch
3. **Leiten** – $C$ entlädt sich über Diac ins Gate → Triac zündet, Last bekommt Strom
4. **Löschen** – im Nulldurchgang sperrt der Triac, Spiel beginnt neu

**Steuerung:** $P$ kleiner → $C$ schneller geladen → $\alpha$ kleiner → **mehr** Leistung.

**Signalverläufe:** Netz 230 V/50 Hz (Scheitelwert 325 V) → Lastspannung erst ab $\alpha$ (z. B. 60°) → ein Zündimpuls pro Halbwelle.

## 4. Rechenbeispiel (Heizstrahler 1000 W an 230 V, 50 Hz)

Formeln (ohmsche Last):
$$
T = \frac{1}{f} = 20\ \text{ms}, \qquad
t_Z = \frac{\alpha}{360°}\cdot T
$$
$$
U_{eff} = U\cdot\sqrt{1-\frac{\alpha}{180°}+\frac{\sin(2\alpha)}{2\pi}},
\qquad P = \frac{U_{eff}^2}{R}
$$

Lösung:
- $R = \dfrac{U^2}{P_N} = \dfrac{230^2}{1000} = 52{,}9\ \Omega$
- $t_Z(60°) = 3{,}33$ ms, $t_Z(90°) = 5{,}00$ ms

| $\alpha$ | Faktor | $U_{eff}$ | $P$ | $I$ |
|---|---|---|---|---|
| 0° | 1,000 | 230,0 V | 1000 W | 4,35 A |
| 60° | 0,805 | 206,3 V | 804,5 W | 3,90 A |
| 90° | 0,500 | 162,6 V | 500,0 W | 3,07 A |

- Bei $\alpha \approx 0°$ fließen **4,35 A > 4 A** → der BT136 ist zu knapp, größerer Triac (z. B. 8 A) mit Kühlkörper nötig.

## 5. Anwendungen

Lichtdimmer (Glüh-/Halogenlampen) · Drehzahlsteller (Universalmotoren: Bohrmaschine, Staubsauger) · Heizungssteuerung (Herdplatten, Heizlüfter, oft Schwingungspaketsteuerung) · Halbleiterrelais SSR (Nullspannungsschalter, verschleißfrei) · Sanftanlauf (Motoren, Pumpen) · Haushaltsgeräte.

**Grenzen:** steiler Stromanstieg beim Zünden → Oberschwingungen und Funkstörungen → **Entstördrossel + X-Kondensator** (EMV). Bei induktiver Last schützt ein **RC-Snubber** vor zu hohem $dv/dt$. LED-Lampen brauchen dimmbare Treiber.

## 6. Merksätze

- Diac: 2 Anschlüsse, kein Gate, kippt ab ≈ 32 V in **beide** Richtungen → Zündhilfe.
- Triac: 3 Anschlüsse, wie zwei antiparallele Thyristoren, Zündung über Gate-Strom, Löschen im Nulldurchgang.
- **Phasenanschnitt:** je später gezündet wird (großes $\alpha$), desto kleiner $U_{eff}$ und $P$.
$$
P = P_{max}\cdot\left(1-\frac{\alpha}{180°}+\frac{\sin 2\alpha}{2\pi}\right),
\qquad \alpha = 90° \Rightarrow \text{halbe Leistung}
$$
