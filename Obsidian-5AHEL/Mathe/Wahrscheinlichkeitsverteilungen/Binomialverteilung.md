---
tags:
  - mathe/wahrscheinlichkeitsverteilungen
---

**9.16**

1. X … Anzahl der Fasern kürzer als 45 mm

   $P(X=3) = \binom{5}{3}\cdot 0,75^3\cdot 0,25^2 = 0,2637$ , $p = 0,75$

   W-Rechner: Binomial: $n=5$, $x=3$, $p=0,75$

2. $P(2\le X \le 4) = P(X=2)+P(X=3)+P(X=4) = 0,74$

3. ges: Erwartungswert $E(X)=\mu=$ ?

   $E(X) = n\cdot p = 10\cdot 0,75 = 7,5$

4. Wahrscheinlichkeit, dass min 9 und max 10 von 12 kürzer als 45 mm sind.

---

**9.18** — X … Anzahl der Tage, an denen es angeboten wird

1. $P(X\ge 2) = 0,5551$
2. $P(X\le4) = P(X=0)+\dots+P(X=4) = \sum_{k=0}^4 \binom{10}{k} 0,25^k \cdot 0,75^{10-k}$

---

**9.20** — X … Anzahl der grünen Gummibärchen

2. $p = 0,13$, $n = 10$: $P(X=3)=0,0995$, $P(X\ge 1)$, $P(X\le 3)$

4. $P(\text{mind. 1 grünes}) > 0,95$ , ges: $n$

   $1-P(\text{kein grünes}) > 0,95$

   $1-\binom{n}{0}\cdot 0,13^0\cdot 0,87^n > 0,95$

   $1-0,87^n > 0,95$

   GeoGebra CAS: NLöse($1-0,87^x=0,95$) → 21,51 → **mindestens 22 Stück** herausnehmen

5. ges: $p$

   $P(\text{mind. 1 grünes}) \ge 0,9$

   $1-\binom{10}{0}\cdot p^0\cdot(1-p)^{10} \ge 0,9$

   $1-(1-p)^{10} \ge 0,9$

   GeoGebra CAS: NSolve($1-(1-p)^{10}=0,9$, p) → $\{0,20567 \le p \le 1\}$

   min 20,6 %

---

**9.25**

$p=0,1$ Stornierung, $n=600$, X … Anzahl der stornierten Sitzplätze

$P(X<45) = P(X\le 44)$ → W-Rechner → $0,0146 = 1,46\%$
