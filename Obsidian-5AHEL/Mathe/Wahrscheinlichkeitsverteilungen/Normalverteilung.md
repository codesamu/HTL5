---
tags:
  - mathe/wahrscheinlichkeitsverteilungen
---

- stetige Zufallsvariable X, d. h. sie kann jeden Wert annehmen (z. B. Füllmengen in Getränkeflaschen)

## Wahrscheinlichkeitsfunktion (Dichtefunktion) $f(x)$

Gauß'sche Glockenkurve

*(Bild: Gauß-Glockenkurve – im Notion-Original ansehen)*

$$
\int_{-\infty}^{\infty} f(x)\,dx = 1
$$

Frage: $P(X=500) = f(500)$ macht keinen Sinn.

$P(X\le 400) = P(X<400)$ = sinnvoll, ebenso $P(490\le X \le 520)$

## Verteilungsfunktion (aufsummierte Wahrscheinlichkeit) $F(x)$

$\to P(X\le x_0) = F(x_0)$, also $P(X\le400) = F(400)$

Berechnung von Wahrscheinlichkeiten:

$$
f(x) = \frac1{2\pi\cdot\sigma}\cdot e^{-\frac12\left(\frac{x-\mu}{\sigma}\right)^2}
$$

$$
P(X\le400) = F(400) = \int_{-\infty}^{400} f(x)\,dx
$$

Dichtefunktion:

*(Bild: Dichtefunktion – im Notion-Original ansehen)*

Verteilungsfunktion $F(x)$:

*(Bild: Verteilungsfunktion – im Notion-Original ansehen)*

$P(X \le \mu) = 0,5$

---

**9.65**

$\mu = 35\,\text{cm}$, $\sigma = 2\,\text{cm}$

1. W-Rechner: $P(X\le40) = 0,9938$ → Ausschuss: $1-0,9938 = 0,0062$
2. $0,20 = P(X\le x_0)$ → $x_0 = 33,3168$
3. $X_{unten} = \mu-a$, $X_{oben} = \mu+a$

   $P(X\le X_{unten}) = 0,05$, $P(X\le X_{oben}) = 0,95$

   $X_{unten} = 31,7103$, $X_{oben} = 38,2897$

   90 % aller Holzscheitel aus dem Bereich $[31,71; 38,29]$
4. $P(34\le X\le 36) = 0,4$

---
9.71

$\mu = 68g$
ges: $\sigma$

1.Möglichkeit:
	NLöse(Normal(68,x,63)=0.1)
	$\sigma = 3.9$
2.Möglichkeit:
	W-Rechner mit $\mu =0$ und $\sigma=1$
	$Z_0$ in Ursprüngliche Formel einsetzen:
	$$
			\sigma = \frac{x_0-\mu}{z_0}
	$$

---
9.73
$\mu=1.5kg=1500g$
$\sigma=2dag=20g$
1. W-Rechner: $P(X\le 1460)+P(X\ge 1540)=4.55\%$
2. ges:$\mu$
	W-Rechner:  $\mu =0$ und $\sigma=1$ 
$$
Z=\frac{x-\mu}{\sigma}=-2.33
$$
$$
Z_{0}=\frac{x_{0}-\mu}{\sigma} \\-2.33=\frac{1470-\mu}{20} \\ \mu = 1516.6g
$$
3. $\mu = 1500g$
	ges. $\sigma$
	$\sigma$ NLöse(Normal(1500,x,1470)=0.01) = 12.9g

---
9.76
1. P($X\le 1$)=8.08%
2. ges: $\mu \space \& \space \sigma$
	Gleichungssystem:
	Normal(x,y,1.02)=0.04
	Normal(x,y,1.1)=0.95
	$\mu = 1.061kg$
	$\sigma = 0.0236kg$
