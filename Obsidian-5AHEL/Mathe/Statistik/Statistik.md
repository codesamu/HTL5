---
tags:
  - mathe/statistik
---

Beschreibende Statistik (Buch 2. Kl., ab S. 268).

## Urliste und Häufigkeiten

- **Urliste**: alle erhobenen Werte, in der Reihenfolge der Erhebung.
- **Absolute Häufigkeit $h_i$**: wie oft ein Wert vorkommt.
- **Relative Häufigkeit**: $r_i = \dfrac{h_i}{n}$
- **Prozentuelle Häufigkeit**: $p_i = r_i \cdot 100\,\%$

Es gilt $\sum h_i = n$ und $\sum r_i = 1$.

Bei vielen verschiedenen Werten fasst man sie zu **Klassen** zusammen (Buch 2. Kl. S. 268).

→ [[Bsp 1 (Urliste, Häufigkeiten)]] — Geschwisterzahlen, Häufigkeitstabelle, Lagemaße, Boxplot

## Lagemaße

- **Arithmetisches Mittel:** $\bar x = \mu = \dfrac{1}{n}\sum x_i h_i = \sum x_i r_i$
- **Median** $\tilde x = q_2$: mittlerer Wert der sortierten Liste; bei geradem $n$ das Mittel der beiden mittleren Werte.
- **Quartile** $q_1, q_3$: Median der unteren bzw. oberen Hälfte.
- **Spannweite:** $R = x_{max} - x_{min}$
- **Interquartilsabstand:** $d = q_3 - q_1$ — robuster gegen Ausreißer als $R$.
- **Modus**: der am häufigsten vorkommende Wert.

Der Median sagt: ca. 50 % liegen darunter, 50 % darüber. Der Boxplot zeigt $x_{min}$, $q_1$, $q_2$, $q_3$, $x_{max}$.

## Streumaße

**Grundgesamtheit:**

$$
\sigma^2 = \frac{1}{N}\sum_{i=1}^{N}(x_i-\mu)^2, \qquad \sigma = \sqrt{\sigma^2}
$$

**Stichprobe** (mit $n-1$ im Nenner, weil $\mu$ aus derselben Stichprobe geschätzt wird):

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\mu)^2, \qquad s = \sqrt{s^2}
$$

→ [[Varianz und Standardabweichung]] — Rechenbeispiele 10.26 und 10.30
