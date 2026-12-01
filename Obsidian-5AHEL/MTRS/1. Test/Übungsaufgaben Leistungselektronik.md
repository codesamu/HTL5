---
tags:
  - mtrs/test-1
  - mtrs/leistungselektronik
  - mtrs/uebungen
---
Zusammenfassung von `Dateien/Uebungsaufgaben_Leistungselektronik.pdf` (6 Seiten).
**Leistungs-MOSFET · IGBT · Diac · Triac**, Netz 230 V / 50 Hz. Mit Dezimalkomma rechnen, Zwischenergebnisse erst am Ende runden.

## 1. Formelsammlung

| Thema | Formel |
|---|---|
| Leitverluste MOSFET | $P_{leit} = I_D^2 \cdot R_{DS(on)} \cdot D$ |
| Schaltverluste (linear) | $P_{sw} = \tfrac{1}{2}\cdot U_{DS}\cdot I_D\cdot (t_r + t_f)\cdot f$ |
| Gatetreiberleistung | $P_G = Q_g \cdot U_{GS} \cdot f$ |
| Gate-Spitzenstrom | $I_{G,max} = U_{GS} / R_G$ |
| IGBT-Durchlassspannung | $U_{CE} = U_0 + r_{CE}\cdot I_C$ |
| IGBT-Schaltverluste | $P_{sw} = (E_{on} + E_{off})\cdot f$ |
| Sperrschichttemperatur | $T_j = T_a + P_{ges}\cdot R_{th(j-a)}$ |
| Blindwiderstand Kondensator | $X_C = \dfrac{1}{2\pi f C}$ |
| Phasenwinkel RC-Glied | $\varphi = \arctan\dfrac{R}{X_C}$ |
| Effektivwert Phasenanschnitt | $U_{eff} = U_{max}\cdot\sqrt{\dfrac{1}{2} - \dfrac{\alpha}{2\pi} + \dfrac{\sin 2\alpha}{4\pi}}$ |
| Leistung Phasenanschnitt | $P = P_N\cdot\left(1 - \dfrac{\alpha}{\pi} + \dfrac{\sin 2\alpha}{2\pi}\right)$ |
| Gleichrichtwert Phasenanschnitt | $I_{avg} = \dfrac{U_{max}}{R}\cdot\dfrac{1 + \cos\alpha}{\pi}$ |

> Achtung: Der Effektivwert steht hier in **Bogenmaß** ($\alpha$ in rad), die Präsentation [[Diac & Triac]] schreibt dieselbe Formel mit $\alpha/180°$ — beides ist identisch, nur die Einheit im Bruch unterscheidet sich.

## 2. Variablenverzeichnis (Auszug)

$U_{DS}, U_{GS}, U_{GS(th)}$ · $I_D$ · $R_{DS(on)}$ · $Q_g$ · $R_G$ · $t_r, t_f$ · $f$ · $D$ (Tastgrad 0…1) · $P_{leit}, P_{sw}, P_{ges}$ · $U_{CE}, U_0, r_{CE}$ · $I_C$ · $E_{on}, E_{off}$ · $T_j, T_a, T_C$ · $R_{th(j-a)}, R_{th(j-c)}, R_{th(c-h)}, R_{th(h-a)}$ · $U_{BO}$ · $X_C, Z, \varphi$ · $U, U_{max}, U_{eff}$ · $\alpha$ · $I_{GT}, U_{GT}$ · $U_{T0}, r_T$ · $I_{avg}, I_{eff}$ · $I_H$

## 3. Teil A — Leistungs-MOSFET (Aufgaben 1–5)

1. **Grundlagen:** drei Anschlüsse + Ansteuerung des n-Kanal-Anreicherungs-MOSFET; „selbstsperrend“; Body-Diode (Richtung).
2. **Leitverluste:** $R_{DS(on)} = 45$ mΩ, $I_D = 12$ A, $D = 1$ → $P_{leit}$, dann bei doppeltem Strom (quadratischer Zusammenhang).
3. **Gate-Ansteuerung:** $Q_g = 40$ nC, $U_{GS} = 12$ V, $f = 100$ kHz, $R_G = 10$ Ω → $P_G$, $I_{G,max}$; warum das Gate nie offen bleiben darf.
4. **Verlustbilanz:** 48 V / 10 A, $R_{DS(on)} = 20$ mΩ, $t_r = 40$ ns, $t_f = 30$ ns, 100 kHz, $D = 0{,}5$, $R_{th(j-a)} = 30$ K/W, $T_a = 40$ °C → $P_{leit}$, $P_{sw}$, $P_{ges}$, $T_j$ (zulässig bei 150 °C?).
5. **Temperaturabhängigkeit:** $R_{125} = 1{,}6\cdot R_{25}$, 15 A, $R_{th(j-c)} = 1$ K/W, $T_C = 100$ °C → Leitverluste bei 25/125 °C, max. Dauerstrom, warum der **positive Temperaturkoeffizient** das Parallelschalten erleichtert.

## 4. Teil B — IGBT (Aufgaben 6–9)

6. **Grundlagen:** aus welchen zwei Bauelementen setzt sich das IGBT-Verhalten zusammen; zwei Anwendungen; je ein Vor-/Nachteil gegenüber MOSFET.
7. **Leitverluste:** $U_0 = 0{,}9$ V, $r_{CE} = 30$ mΩ, $I_C = 40$ A, $D = 0{,}4$ → $U_{CE}$, Verlustleistung beim Leiten, $P_{leit}$.
8. **Gesamtverluste & Kühlkörper:** $f = 10$ kHz, $E_{on} = 2{,}5$ mJ, $E_{off} = 3{,}5$ mJ, $T_{j,max} = 125$ °C, $T_a = 45$ °C, $R_{th(j-c)} = 0{,}35$ K/W, $R_{th(c-h)} = 0{,}1$ K/W → $P_{sw}$, $P_{ges}$, max. $R_{th(h-a)}$.
9. **Frequenzgrenze & Bauteilwahl:** $P_{ges,max} = 100$ W → $f_{max}$; „Tail-Strom“; Entscheidung MOSFET vs. IGBT für Schaltnetzteil 24 V/20 A @ 200 kHz, Frequenzumrichter 400 V/50 A @ 8 kHz, Synchrongleichrichter 12 V/40 A @ 300 kHz.

## 5. Teil C — Diac (Aufgaben 10–12)

10. **Grundlagen:** Kennlinie skizzieren/beschreiben, Kippspannung $U_{BO}$, Rolle im Dimmer.
11. **RC-Phasenschieber:** $R = 100$ kΩ, $C = 100$ nF, $U = 230$ V, 50 Hz, $U_{BO} = 32$ V → $X_C$, $U_C$ (Effektiv- und Scheitelwert), Nacheilwinkel $\varphi$.
12. **Zündwinkel & Grenzfall:** $u(t) = U_{max}\sin\omega t$ → $\alpha$, bei dem $u_C$ erstmals $U_{BO}$ erreicht; bei $R = 470$ kΩ $U_{C,max}$ berechnen und beurteilen, ob der Diac noch zündet.

## 6. Teil D — Triac (Aufgaben 13–16)

13. **Grundlagen & Gate-Vorwiderstand:** Anschlüsse, Unterschied zum Thyristor; vier Zündquadranten (welche bevorzugt); $I_{GT} = 50$ mA, $U_{GT} = 1{,}3$ V, $U_{St} = 12$ V → $R_V$ aus **E12-Reihe** (Zündung muss sicher erfolgen → nächstkleinerer Wert).
14. **Phasenanschnitt mit Heizlast:** $P_N = 2300$ W, 230 V, $\alpha = 90°$ → $R$, $I_N$, $U_{eff}$, $P$.
15. **Leistung, Strom, Triac-Verluste:** $\alpha = 60°$, $U_{T0} = 1{,}0$ V, $r_T = 20$ mΩ, $R_{th(j-a)} = 5$ K/W, $T_a = 40$ °C → $P$, $U_{eff}$, $I_{eff}$, $I_{avg}$, $P_{V,T} = U_{T0}\cdot I_{avg} + r_T\cdot I_{eff}^2$, $T_j$.
16. **Induktive Last & Schutzbeschaltung:** Probleme nach dem Stromnulldurchgang; Wirkung eines **RC-Snubbers** ($dv/dt$, Fehlzündung); **Haltestrom** $I_H$ und Flackern bei kleiner Last (LED 3 W); **Netzrückwirkung/EMV** beim Phasenanschnitt und Gegenmaßnahmen.
