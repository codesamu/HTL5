---
tags:
  - dic/abschlussarbeit
---

Überarbeitete, sprachlich geglättete Fassung des [[Abschlussarbeit – Entwurf|Entwurfs]] — gleicher Aufbau, gleicher VHDL-Code, aber ohne die „du"-Formulierungen des ersten Entwurfs.

> [!warning] Nicht automatisch exportiert
> Auch diese Fassung ist zu lang für einen einzelnen Export. Vollständiger Text im Original:
>
> [DIC Abschlussarbeit (final) in Notion](https://app.notion.com/p/42562c2b0df9813281f6db74dd04f8a4)

## Aufbau

- Blockschaltbild (S. 5–6, 80–81, 166–168) — *Bild im Original*
- Zustandsdiagramm (S. 6–7, 158–165) — *Bild im Original*
- SPI-Master: Entity, Architektur, Instanziierung, vollständiges Listing
- SPI clock divider: Entity, Berechnung, Assertions, Prozess, vollständiges Listing
- SPI shift register: Entity, internes Register, Schieben, vollständiges Listing
- SPI FSM: Entity, Zustände, `IDLE`/`TRANSFER`, `last_bit_seen`, Verhalten der Flanken

Inhaltlich identisch mit dem ersten Dokument; nützlich ist vor allem der Vergleich der beiden Fassungen.
