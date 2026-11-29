---
tags:
  - labor/wechs
---
## Gegeben

$V_{cc} = \pm 15\,\text{V}$

$I_c = 4\,\text{mA}$

---

## $R_E$

Diodenspannung:

$$
U_{D1} + U_{D2} = 1{,}4\,\text{V}
$$

$U_{R_E}$ (T3 hat 0,7 V $U_{BE}$):

$$
U_{R_E} = 1{,}4\,\text{V} - 0{,}7\,\text{V} = 0{,}7\,\text{V}
$$

$$
R_E = \frac{U_{R_E}}{I_0} = \frac{0{,}7\,\text{V}}{4\,\text{mA}} = 175\,\Omega
$$

---

## $R_{C1} = R_{C2} = R_c$

Emitterspannung beider Transistoren: $U_E = -0{,}7\,\text{V}$

Untere Grenze der Kollektorspannung:

$$
U_{c,min} = -0{,}7\,\text{V} + 0{,}2\,\text{V} = -0{,}5\,\text{V}
$$

Obere Grenze = $+15\,\text{V}$

Kollektor-Arbeitspunkt:

$$
U_{CQ} = \frac{15\,\text{V} - 0{,}5\,\text{V}}{2} = 7{,}25\,\text{V}
$$

$$
R_c = \frac{V_{cc} - U_{CQ}}{I_C/2} = \frac{15\,\text{V} - 7{,}25\,\text{V}}{2\,\text{mA}} = 3{,}87\,\text{k}\Omega
$$

---

## $R_B$

$$
U_{B3} = -15\,\text{V} + 1{,}4\,\text{V} = -13{,}6\,\text{V}
$$

Diodenstrom annehmen → 1 mA, $h_{fe} = 200$:

$$
I_B = \frac{I_c}{\beta} = \frac{4\,\text{mA}}{200} = 20\,\mu\text{A}
$$

$$
I_{RB} = I_D + I_B = 1{,}02\,\text{mA}
$$

$$
R_B = \frac{13{,}6\,\text{V}}{1{,}02\,\text{mA}} = 13{,}3\,\text{k}\Omega
$$

## Dateien

- [[Differenzverstaerker_Gruppe2.pdf]] · [[Differenzverstaerker_Gruppe2.docx]] — Abgabe
