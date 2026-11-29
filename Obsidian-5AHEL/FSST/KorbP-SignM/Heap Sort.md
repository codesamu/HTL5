---
tags:
  - fsst/algorithmen
---

## 1. Was ist Heap Sort?

**Heap Sort** ist ein Sortieralgorithmus, der eine spezielle Datenstruktur namens **Heap** verwendet. Er sortiert eine Liste, indem er zunächst einen Heap aufbaut und anschließend immer wieder das größte bzw. kleinste Element an die richtige Position verschiebt.

Heap Sort gehört zu den effizienteren klassischen Sortierverfahren und besitzt eine Laufzeit von **O(n log n)**.

---

## 2. Herkunft und Verwendung

Heap Sort wurde **1964 von J. W. J. Williams** entwickelt.

Der Algorithmus basiert auf der Datenstruktur **Heap**, die auch unabhängig vom Sortieren verwendet wird, beispielsweise für **Prioritätswarteschlangen (Priority Queues)**.

Heap Sort ist besonders interessant, wenn eine garantierte Laufzeit von **O(n log n)** gewünscht wird und gleichzeitig nur sehr wenig zusätzlicher Speicher verwendet werden soll.

---

## 3. Wichtige Eigenschaften

| Eigenschaft | Heap Sort |
|---|---|
| Best Case | O(n log n) |
| Average Case | O(n log n) |
| Worst Case | O(n log n) |
| Zusätzlicher Speicher | O(1) |
| Stabil | ❌ Nein |
| In-place | ✅ Ja |

### Warum O(n log n)?

1. **Heap aufbauen:** O(n)
2. **n-mal größtes Element entfernen und Heap wiederherstellen:** O(n log n)

Damit ergibt sich insgesamt **O(n log n)**.

---

## 4. Was ist ein Heap?

Ein Heap ist ein spezieller **Binärbaum**. Beim **Max-Heap** gilt:

> Jeder Elternknoten ist größer oder gleich seinen Kindern.

Beispiel:

```text
        9
       / \
      7   8
     / \ / \
    4  2 6  3
```

Die größte Zahl befindet sich dadurch immer **oben an der Wurzel**.

Für Heap Sort verwenden wir normalerweise einen **Max-Heap**, wenn wir aufsteigend sortieren wollen.

---

## 5. Wie funktioniert Heap Sort?

Nehmen wir diese Liste: `7, 2, 9, 4, 1, 6, 8, 3, 5, 0`

### Schritt 1: Max-Heap erstellen

```text
        9
       / \
      5   8
     / \ / \
    4  1 6  7
   / \
  3   2
 /
0
```

Jetzt befindet sich **9** an der ersten Position.

### Schritt 2: Größtes Element nach hinten

Wir tauschen die Wurzel mit dem letzten Element: `9 ↔ 0`. Die 9 steht jetzt an ihrer endgültigen Position.

### Schritt 3: Heap wiederherstellen

Durch **Heapify** wird der verbleibende Bereich wieder zu einem gültigen Max-Heap gemacht. Danach steht wieder das größte noch nicht sortierte Element oben.

### Schritt 4: Wiederholen

```text
Max-Heap
   ↓
größtes Element nach hinten
   ↓
Heapify
   ↓
nächstes größtes Element
   ↓
...
```

Am Ende ist die komplette Liste sortiert.

---

## 6. Was bedeutet „Heapify"?

**Heapify** bedeutet, einen Teil des Baumes wieder zu einem gültigen Heap zu machen. Wenn ein Elternknoten kleiner als eines seiner Kinder ist, wird er mit dem größeren Kind getauscht.

```text
      3                8
     / \      →       / \
    8   5            3   5
```

Damit ist die Max-Heap-Eigenschaft wieder hergestellt.

---

## 7. Python-Code

Der Code soll die Anzahl der Zahlen über **n** festlegen, z. B. `n = 10000`. Danach werden `n` eindeutige Zufallszahlen erzeugt und mit Heap Sort sortiert.

Wichtig: Für die eigentliche Sortierung **nicht** `sorted()` oder `.sort()` verwenden, sondern den eigenen Heap-Sort-Algorithmus.

Die Laufzeit kann mit

```python
start = time.perf_counter()
end = time.perf_counter()
```

gemessen werden; die Laufzeit ergibt sich aus `end - start`.

---

## 8. Laufzeitexperiment

Zwei Messungen: `n = 10.000` und `n = 20.000` (also verdoppelt).

Da Heap Sort **O(n log n)** besitzt, erwarten wir **nicht** die vierfache Laufzeit. Bei einer Verdopplung gilt ungefähr:

$$
\frac{2n \log(2n)}{n \log(n)} = 2 \cdot \frac{\log(2n)}{\log(n)}
$$

Die Laufzeit sollte also ungefähr **etwas mehr als doppelt so groß** werden.

---

## 9. Beispiel für die Auswertung

| Anzahl n | Laufzeit |
|---|---|
| 10.000 | [Messwert eintragen] |
| 20.000 | [Messwert eintragen] |

Danach berechnen wir das Verhältnis. Beispiel: 0,01 s bei 10.000 und 0,022 s bei 20.000 → `0,022 / 0,01 = 2,2`. Die Laufzeit ist also ungefähr **2,2-mal so groß** geworden — das passt zur erwarteten Entwicklung von O(n log n).

Wichtig: Reale Messungen können aufgrund von Computerleistung, Hintergrundprozessen und Zufallsschwankungen abweichen.

---

## 10. Stabilität

Heap Sort ist **nicht stabil**. Wenn zwei Elemente denselben Wert besitzen, kann sich ihre ursprüngliche Reihenfolge verändern: `(5, A), (5, B)` → `(5, B), (5, A)`.

Bei unserem Experiment verwenden wir eindeutige Zufallszahlen, deshalb spielt Stabilität dort praktisch keine Rolle.

---

## 11. Vorteile und Nachteile

**Vorteile**

- Garantierte Laufzeit von **O(n log n)**
- Benötigt nur **O(1) zusätzlichen Speicher**
- Funktioniert direkt auf dem vorhandenen Array
- Keine zusätzlichen großen Datenstrukturen notwendig

**Nachteile**

- **Nicht stabil**
- Etwas schwieriger zu verstehen als Bubble Sort oder Insertion Sort
- In der Praxis häufig schlechtere Cache-Eigenschaften als andere O(n log n)-Algorithmen
- Heapify und die Heap-Struktur müssen verstanden werden

---

## 12. Das Wichtigste für den Vortrag

- **Heap** — Binärbaum, beim Max-Heap ist der Elternknoten immer größer als seine Kinder.
- **Max-Heap** — die größte Zahl befindet sich immer an der Wurzel.
- **Heapify** — stellt die Heap-Eigenschaft wieder her.
- **Heap Sort** — größtes Element nehmen → nach hinten verschieben → Heapify → wiederholen.
- **O(n log n)** — die Laufzeit wächst ungefähr proportional zu n · log(n).
- **O(1) Speicher** — nur sehr wenig zusätzlicher Speicher nötig.
- **Instabil** — gleiche Elemente behalten ihre Reihenfolge nicht garantiert bei.

---

## Kurz erklärt in 30 Sekunden

> „Heap Sort ist ein Sortieralgorithmus, der einen Max-Heap verwendet. Dabei steht das größte Element immer oben. Wir tauschen dieses größte Element mit dem letzten noch unsortierten Element und stellen anschließend mit Heapify den Heap wieder her. Das wiederholen wir, bis alle Elemente sortiert sind. Heap Sort hat im Best-, Average- und Worst-Case eine Laufzeit von O(n log n), benötigt nur O(1) zusätzlichen Speicher und ist nicht stabil."

## Dateien

- [[Heap Sort – presentation.pptx]] · [[Heap Sort – presentation white.pptx]]
- [[Heap Sort – code.py]] — Implementierung zur Präsentation
