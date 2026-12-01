---
tags:
  - mtrs/test-1
  - mtrs/sensorik
  - mtrs/optische-sensoren
---
Zusammenfassung von `Dateien/010_Präsentation_optischeSensoren_Photodioden_Photoelemente_2Klasse_MTRS.pdf` (51 Folien, Prof. Eibl). Quelle: Schiessle, *Industriesensorik*.

**Lernziele:** Was sind optische Sensoren? Wie funktionieren sie? Welche Arten gibt es? Wo werden sie verwendet?

## 1. Grundlagen

- Optische/optoelektronische Sensoren sind Teilgebiet der **Industriesensorik**.
- Sie erfassen technische Informationen über den physikalischen Zustand von Messobjekten und Prozessen mit **elektromagnetischen Wellen** im UV-, sichtbaren und IR-Bereich.
- Elektromagnetisches Spektrum: 15 Zehnerpotenzen (technischer Wechselstrom … Gammastrahlung).
- **Auge:** ca. 1 Oktave, $\lambda = 400\ldots800$ nm.
- Wellenlänge: $\lambda = c/f$.

### Entdeckungsgeschichte
| Person | Beitrag |
|---|---|
| W. Hallwachs (1888) | geladene Zinkplatte verliert negative Ladung unter UV-Licht |
| P. Lenard | austretende Ladungsträger sind **Elektronen**, abhängig nur von der **Wellenlänge** |
| A. Einstein (1905) | Strahlung = Gesamtheit von **Photonen/Lichtquanten** → erklärt den Hallwachs-Effekt = **Photoeffekt** |

## 2. Photoelektrischer Effekt und Energiebändermodell

- Photonen geben ihre Energie an die Atomhülle ab und **regen** sie energetisch an.
- **Energiebändermodell** (kristalline Festkörper): Elektronen werden auf äußere Schalen angehoben.
  - **Valenzelektronen** → Energieniveau im **Valenzband**
  - freibewegliche **Leitungselektronen** → **Leitungsband**
- **Bandlücke** $\Delta E_G$ zwischen Valenz- und Leitungsband:
  - Metalle: Bänder überlappen → hohe Leitfähigkeit
  - **Halbleiter/Isolatoren:** endliche Bandlücke → erst Photonenenergie $E_{Ph} \ge \Delta E_G$ erzeugt freie Ladungsträger
  - **Fermi-Energie** als Bezugsniveau (absolute 0)
  - **Halbmetalle:** energetische Überlappung, Löcher im Valenzband

### Die drei photoelektrischen Effekte
1. **Äußerer photoelektrischer Effekt** – Photonenenergie so groß, dass Elektronen den Festkörper **verlassen**.
2. **Innerer photoelektrischer Effekt** – in der **Sperrschicht** eines pn-Halbleiters entstehen **Ladungsträgerpaare**.
3. **Photoionisation** (atomarer Photoeffekt) – Gas ionisiert durch kurzwellige Strahlung (UV, Röntgen, Gamma).

### Sensoreffekt → Bauelement
| Effekt | Bauelemente |
|---|---|
| äußerer Photoeffekt | Photozellen, Photovervielfacher (Photomultiplier) |
| innerer Photoeffekt | Photowiderstände, IR-Detektoren |
| Sperrschicht-Photoeffekt | Se-, Si-, Ge-Photoelement; Si-, Ge-Photodiode; Si-Phototransistor |
| Photoionisation | UV-, Röntgen-, Gamma-Sensoren |

## 3. Vakuum-Photozelle

- Evakuierter Glaskolben mit **hohlspiegelförmiger Photokathode K** und **Anode A**.
- Photonen müssen eine Energie größer als die **Austrittsarbeit** haben, damit Elektronen austreten.
- Das **Kathodenmaterial** bestimmt die **spektrale Empfindlichkeit**; die angelegte Gleichspannung $U$ beeinflusst den Photostrom (Kennlinienfeld, Sättigung).
- **Messtechnik:** Empfindlichkeit konstant, für Cs- bzw. Cs-Sb-Kathoden ca. **0,001 µA/lx**; Grenzfrequenz ca. **1 GHz** (kurze Laufzeit A→K) → sehr schnelle Vorgänge erfassbar.

## 4. Photomultiplier (Sekundär-Elektronenvervielfacher)

- Aufbau: evakuierter Glaskolben G, Anode A und mehrere **Dynoden D**.
- Jede Dynode schlägt Sekundärelektronen frei → **Verstärkungsfaktor bis ca. $10^8$**.
- Damit lassen sich **einzelne Photonen** als einzelne elektrische Impulse nachweisen.
- Grenzfrequenz ebenfalls ca. **1 GHz**.

## 5. Photowiderstand (photoresistiver Elementarsensor)

- **Sperrschichtfreies** Halbleiterbauelement mit Widerstandskörper aus **Halbleitermischkristallen**.
- Widerstand sinkt mit steigender Beleuchtung (Widerstands­kennlinie, träge, aber einfach und billig).
- **Anwendungen:** Dämmerschaltungen, Flammwächter (Ölheizungen), Lichtschranken.

## 6. Photodioden

**Systematik:** PN-Photodiode · **PIN**-Photodiode (Intrinsic/eigenleitend) · **APD** (Avalanche-Pin-Diode) · Photodiodenarrays.

### PN-Photodiode — Ablauf
1. p- und n-Zone; Löcher diffundieren in die n-Zone, Elektronen in die p-Zone.
2. Rekombination an der Berührungsstelle → **ladungsträgerfreie Sperrschicht**.
3. Diffusion endet bei der **Diffusionsspannung** (Si: ca. 0,7 V).
4. Für hohe Empfindlichkeit: **dünne Sperrschicht dicht unter der Oberfläche** (hoher Lichtabsorptionskoeffizient, steigt mit kleinerer Wellenlänge).
5. Betrieb in **Sperrrichtung**; Licht wird mit **Linsenoptik** auf die Sperrschicht konzentriert.
6. Photonen erzeugen **Elektronen-Loch-Paare**; im Feld der Sperrschicht werden sie getrennt (Löcher → p, Elektronen → n) → **Außenstrom $I_{FD}$** = **photokonduktiver Betrieb**.

## 7. Photoelement (Solarzelle / photovoltaischer Betrieb)

- Nutzt den **Sperrschicht-Photoeffekt**, aber **ohne** Vorspannung: die Diode liefert selbst Spannung/Strom.
- **Drei Betriebsarten:**
  1. **Leerlauf** – Photostrom fließt intern als Durchlassstrom zurück; $U_{LL}$ steigt proportional zur Beleuchtungsstärke $E_V$, aber max. ca. **0,6 V**.
  2. **Kurzschluss** – ganzer Photostrom in den Außenkreis, aber $U = 0$ → **keine Leistung** entnehmbar ($\eta < 10\,\%$).
  3. **Normalbetrieb** – Lastwiderstand bzw. **Impedanzverstärker** parallel, so gewählt, dass die Leistung optimal ist; der Impedanzverstärker verbessert die **Nichtlinearität NL** der Übertragungskennlinie.
- **Spektrale Empfindlichkeit:** Si-Photoelement ≈ **800 nm**, Se-Element ≈ **500 nm**.

## 8. Merkzahlen

| Größe | Wert |
|---|---|
| sichtbares Licht | 400…800 nm |
| Photozellen-Empfindlichkeit | ca. 0,001 µA/lx |
| Grenzfrequenz Photozelle / Multiplier | ca. 1 GHz |
| Verstärkung Photomultiplier | bis $10^8$ |
| Diffusionsspannung Si | ca. 0,7 V |
| Leerlaufspannung Photoelement | max. ca. 0,6 V |
| Si-Photoelement / Se-Element | 800 nm / 500 nm |
