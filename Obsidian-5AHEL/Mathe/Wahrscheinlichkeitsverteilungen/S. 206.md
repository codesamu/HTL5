---
tags:
  - mathe/wahrscheinlichkeitsverteilungen
---

**9.6 b)**

*(Bild: Rechenbeispiel – im Notion-Original ansehen)*

$x_i=0$: $P(X=0)=\frac5{15}\cdot\frac4{14} = \frac2{21}$

$x_i=1$: $P(X=1) = \frac5{15}\cdot \frac{10}{14}+\frac{10}{15}\cdot \frac5{14} = \frac{10}{21}$

$x_i=2$: $P(X=2) = \frac{10}{15}\cdot \frac{9}{14} = \frac37$

$$
E(X) = \mu = \sum x_i\cdot P(X=x_i) = 0\cdot \frac2{21} + 1\cdot \frac{10}{21} + 2\cdot \frac37 = 1,33
$$

Man kann 1,33 nicht weiße Kugeln erwarten bei 2-mal Ziehen.

Varianz:

$$
V(X) = \sum(x_i-\mu)^2 \cdot P(X=x_i) = (0-1,33)^2\cdot \frac2{21} + (1-1,33)^2\cdot \frac{10}{21}+(2-1,33)^2\cdot \frac37 = 0,4125
$$

$\sigma = 0,642$

Man kann $1,33 \pm 0,64$ nicht weiße Kugeln erwarten.

---

**9.10** — X … Gewinn in Euro

- schwarz erscheint: $x_i = 20\,$€ , $P(X=x_i) = \frac{18}{37}$
- rot erscheint: $x_i = -20\,$€ , $P(X=x_i) = \frac{18}{37}$
- grün erscheint: $x_i = -20\,$€ , $P(X=x_i) = \frac1{37}$

$$
E(X) = \sum x_i \cdot P(X=x_i) = 20\cdot \frac{18}{37} + (-20)\cdot \frac{18}{37} + (-20)\cdot \frac1{37} = -0,54\,€
$$
