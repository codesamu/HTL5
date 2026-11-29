---
tags:
  - mathe/wahrscheinlichkeitsverteilungen
---

Zufallsvariable und ihre Verteilungen (Buch 4. Kl., ab S. 205).

## Zufallsvariable

Eine Zufallsvariable $X$ ordnet jedem Ausgang eines Experiments eine Zahl zu (z. B. „Anzahl der Treffer").

- **Wahrscheinlichkeitsfunktion:** $f(x) = P(X = x)$
- **Verteilungsfunktion:** $F(x) = P(X \le x) = \sum_{x_i \le x} f(x_i)$
- **Erwartungswert:** $\mu = E(X) = \sum x_i \cdot f(x_i)$
- **Varianz:** $V(X) = \sigma^2 = \sum (x_i-\mu)^2 \cdot f(x_i)$, Standardabweichung $\sigma = \sqrt{\sigma^2}$

→ [[Formeln]] — Übersicht 9.2
→ [[S. 206]] — Erwartungswert und Varianz, 9.6 und 9.10

## Binomialverteilung

$X \sim B(n;p)$: Anzahl der Treffer bei $n$ unabhängigen Versuchen mit Trefferwahrscheinlichkeit $p$.

$$
P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad E(X) = n \cdot p
$$

→ [[Binomialverteilung]] — 9.16 bis 9.25

## Normalverteilung

Stetige Zufallsvariable: $X$ kann jeden Wert in einem Intervall annehmen, $P(X = x)$ ist daher 0. Stattdessen rechnet man mit Intervallen über die Dichtefunktion (Gauß'sche Glockenkurve):

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}, \qquad
P(X \le x_0) = F(x_0) = \int_{-\infty}^{x_0} f(x)\,dx
$$

$P(X \le \mu) = 0{,}5$; das Integral über die ganze Kurve ist 1.

→ [[Normalverteilung]] — Dichtefunktion, Verteilungsfunktion, 9.65
