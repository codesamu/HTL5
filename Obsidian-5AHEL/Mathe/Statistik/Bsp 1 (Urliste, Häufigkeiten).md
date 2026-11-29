---
tags:
  - mathe/statistik
---

1. Bsp: Anzahl der Geschwister, die 25 Schüler einer Klasse haben

Urliste: 1, 0, 0, 2, 1, 0, 1, 1, 2, 0, 0, 1, 1, 1, 3, 0, 1, 0, 1, 1, 0, 3, 2, 1, 1

| Merkmal **X** | $h_i$ absolute Häufigkeit | $r_i$ relative Häufigkeit | $p_i$ prozentuelle Häufigkeit |
|---|---|---|---|
| 0 | 8 | $\frac8{25} = 0,32$ | 32 % |
| 1 | 12 | $0,48$ | 48 % |
| 2 | 3 | $0,12$ | 12 % |
| 3 | 2 | $0,08$ | 8 % |
| $\sum$ | $25 = n$ | 1 | 100 % |

es gilt: $r_i = \frac{h_i}{n}$ , $p_i = r_i \cdot 100\%$

$$
\sum_{i=0}^k h_i = n \quad \sum_{i=0}^k r_i = 1
$$

Wie viel % der befragten Personen haben höchstens 2 Geschwister?

$$
p = p_0 + p_1 + p_2 = 1-p_3 = 100\%-p_3 = 100\%-8\% = 92\%
$$

---

Klassenbildung: Buch 2.Kl. S268

---

## Lagemaße (Zentralmaße) von stat. Daten

### Das arithmetische Mittel

Bsp: „Geschwister"

$\bar X = \mu = \frac{0\cdot 8 + 1\cdot 12 + 2\cdot 3 + 3\cdot 2}{25} = 0,96$

am besten:

$$
\sum_{i=1}^k x_i \cdot r_i
$$

---

### Median und Quartile

10.19: 15 Personen befragt, wie oft sie im letzten Jahr im Theater waren

Geordnete Urliste: 0, 0, 0, 0, 1, 1, 2, **2**, 3, 3, 5, 6, 7, 8, 27

$\bar X = 4,3$

median $= \tilde q = q_2 = 2$

⇒ ca. 50 % der Befragten sind höchstens 2-mal ins Theater und die anderen 50 % sind mind. 2-mal ins Theater gegangen

---

2. Bsp: Kinder — Größe in cm

Sortierte Urliste: 88,3 ; 91,6 ; 92,4 ; **93,5** ; 94,9 ; 96,4 ; 97,0 ; **97,6** ; 98,1 ; 98,7 ; 99,3 ; **99,8** ; 100,3 ; 103,8 ; 105,1

$\tilde x = q_2 = 97,6$ , $q_1 = 93,5$ , $q_3 = 99,8$

Spannweite: $R = x_{max} - x_{min} = 105,1-88,3 = 16,8\,\text{cm}$

Interquartilsabstand: $d = q_3-q_1 = 99,8-93,5 = 6,3\,\text{cm}$

Modus (Modalwert): der am häufigsten vorkommende Wert

BOXPLOT (Skizze):

*(Bild: Boxplot – im Notion-Original ansehen)*
