---
tags:
  - dic/abschlussarbeit
---

**SPI-Master in VHDL** — Blockschaltbild, Zustandsdiagramm und Code (Taktteiler, Schieberegister, FSM).

> [!warning] Nicht automatisch exportiert
> Dieses Dokument ist deutlich länger als alles andere in diesem Vault (mehrere Seiten VHDL-Code) und ließ sich nicht in einem Stück aus Notion herausziehen. Der vollständige Text steht im Original:
>
> [DIC Abschlussarbeit in Notion](https://app.notion.com/p/3fb62c2b0df98003b42aec6cb2b1044a)

## Inhalt des Originals

1. **Blockschaltbild** (S. 5–6, 80–81, 166–168)
2. **Zustandsdiagramm** (S. 6–7, 158–165)
3. **SPI-Master** (S. 80–81, 87–89, 169–180)
   - Entity-Schnittstelle: Generics `CLK_HZ` (50 MHz), `SPI_HZ` (1 MHz), `DATA_WIDTH` (16)
   - Ports: `clk_sys`, `reset`, `start`, `data_in`, `MOSI`, `SCLK`, `CS`, `busy`, `done`
   - Architektur `structural` mit den Signalen `half_tick`, `divider_enable`, `load_data`, `shift_enable`, `serial_data`
   - Instanziierung von Taktteiler, Schieberegister und FSM, `MOSI <= serial_data;`
4. **SPI clock divider** (S. 81–82, 170–172, 180–183)
   - `HALF_PERIOD = CLK_HZ / (2 * SPI_HZ) = 25` → 25 · 20 ns = 500 ns
   - Assertions: `SPI_HZ <= CLK_HZ / 2` und `CLK_HZ mod (2 * SPI_HZ) = 0`
   - Zähler mit `tick_reg` als kurzem Impuls
5. **SPI shift register** (S. 82–84, 172–173, 183–186)
   - MSB-first über `serial_out <= shift_reg(DATA_WIDTH-1)`
   - `load` hat Vorrang vor `shift_en`; Schieben mit `shift_reg(DATA_WIDTH-2 downto 0) & '0'`
6. **SPI FSM** (S. 84–87, 173–176, 186–193)
   - Zustände `IDLE` und `TRANSFER`; `bit_count`, `last_bit_seen`
   - Steigende Flanke = Sample, fallende Flanke = Shift bzw. Ende (CS HIGH, `done`)
