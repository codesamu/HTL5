---
tags:
  - kisy
  - nlp
  - cfg
---
Angabe: [[A3_1_Context_Free_Grammar.odt]]

## 1 Drei Sätze

| #   | Satz                                                     | Verwendete Regeln                                                              |
| --- | -------------------------------------------------------- | ------------------------------------------------------------------------------ |
| 1   | *the old teacher read a strange book*                    | `S -> NP VP`, `NP -> D ADJ N` (2×), `VP -> V NP`                               |
| 2   | *her dog walked*                                         | `S -> NP VP`, `NP -> D N`, `VP -> V`                                           |
| 3   | *the friendly teacher drove her car beside the old city* | `S -> NP VP`, `NP -> D ADJ N` (2×), `NP -> D N`, `VP -> V NP PP`, `PP -> P NP` |

Jeder Satz hat genau einen Parsebaum.

---

## 2 Syntaxbäume (NLTK)

### 2.1 `the old teacher read a strange book`

```text
                 S
      ___________|________
     |                    VP
     |            ________|_____
     NP          |              NP
  ___|_____      |     _________|_____
 D  ADJ    N     V    D        ADJ    N
 |   |     |     |    |         |     |
the old teacher read  a      strange book
```

`(S (NP (D the) (ADJ old) (N teacher)) (VP (V read) (NP (D a) (ADJ strange) (N book))))`

### 2.2 `her dog walked`

```text
         S
      ___|____
     NP       VP
  ___|___     |
 D       N    V
 |       |    |
her     dog walked
```

`(S (NP (D her) (N dog)) (VP (V walked)))`

### 2.3 `the friendly teacher drove her car beside the old city`

```text
                            S
        ____________________|____________
       |                                 VP
       |                _________________|_________
       |               |        |                  PP
       |               |        |         _________|___
       NP              |        NP       |             NP
  _____|________       |     ___|___     |      _______|___
 D    ADJ       N      V    D       N    P     D      ADJ  N
 |     |        |      |    |       |    |     |       |   |
the friendly teacher drove her     car beside the     old city
```

`(S (NP (D the) (ADJ friendly) (N teacher)) (VP (V drove) (NP (D her) (N car)) (PP (P beside) (NP (D the) (ADJ old) (N city)))))`

---

## 3 Erklärung: *the friendly teacher drove her car beside the old city*

- **S → NP VP:** Subjekt *the friendly teacher* + Prädikat *drove her car beside the old city* – nur eine Zerlegung, daher ein Baum.
- **NP → D ADJ N:** Kopf *teacher* rechts, davor Determinierer *the* und Adjektiv *friendly*.
- **VP → V NP PP:** Kopf *drove* links, dann Objekt *her car* (`NP -> D N`) und PP *beside the old city*.
- **PP → P NP:** *beside* + NP *the old city* (wieder `D ADJ N`).
- Die PP hängt an der VP, weil es kein `NP -> NP PP` gibt: *beside the old city* ist eine Ortsangabe, keine Eigenschaft von *car*.

