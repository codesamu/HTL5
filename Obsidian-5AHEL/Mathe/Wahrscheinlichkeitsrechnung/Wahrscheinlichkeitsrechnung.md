---
tags:
  - mathe/wahrscheinlichkeitsrechnung
---

Grundbegriffe und Rechenregeln der Wahrscheinlichkeitsrechnung (Buch 2. Kl., Kap. 8).

## Grundbegriffe

- **Ereignisraum $\Omega$**: alle möglichen Ausgänge eines Zufallsexperiments.
- **Ereignis $E$**: Teilmenge von $\Omega$, also eine Menge günstiger Ausgänge.
- **Gegenereignis $\bar E$**: $P(\bar E) = 1 - P(E)$ — oft der schnellste Weg („mindestens einmal" → $1 - P(\text{keinmal})$).

## Laplace-Wahrscheinlichkeit

$$
P(E) = \frac{\text{Anzahl der günstigen Fälle}}{\text{Anzahl der möglichen Fälle}}
$$

Gilt nur, wenn alle Ausgänge gleich wahrscheinlich sind.

→ [[Laplace]] — Würfelbeispiel, Gegenereignis, Venn-Diagramme

## Zusammengesetzte Ereignisse

- **Oder, einander ausschließend:** $P(A \vee B) = P(A) + P(B)$
- **Oder, allgemein:** $P(A \vee B) = P(A) + P(B) - P(A \wedge B)$
- **Und, unabhängig:** $P(A \wedge B) = P(A)\cdot P(B)$
- **Und, abhängig:** $P(A \wedge B) = P(A)\cdot P(B|A)$
- **Bedingte Wahrscheinlichkeit:** $P(B|A) = \dfrac{P(A\wedge B)}{P(A)}$

→ [[Zusammengesetzte Ereignisse]]

## Baumdiagramme

**Pfadregel:** Wahrscheinlichkeiten entlang eines Pfades multiplizieren, Wahrscheinlichkeiten mehrerer Pfade addieren. Ziehen ohne Zurücklegen ändert die Wahrscheinlichkeiten im zweiten Zug.

→ [[Baumdiagramme]]

## Übungen

- [[S. 193]] — Laplace, Würfel, Urnen
- [[S. 194]] — Ereignisraum, Gegenereignis, Karten
- [[S. 197–198]] — Unabhängigkeit, bedingte Wahrscheinlichkeit, Bayes
- [[S. 201]] — Ziehen mit/ohne Zurücklegen, Tombola
