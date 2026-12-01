---
tags:
  - miss
  - miss/arbeitszeit
---
![[Arbeitszeit.base]]

## Eintragen

1. Neue Notiz im Ordner `Arbeitszeit` anlegen, Name `JJJJ-MM-TT Thema` (z. B. `2026-12-02 PCB Debug`).
2. Den Block unten einfügen (oder `[[Arbeitszeit-Eintrag]]` als Vorlage einfügen) und `datum`, `stunden`, `kategorie` füllen.
3. Gearbeitet, aber noch nicht im offiziellen Nachweis? `eingetragen: false` stehen lassen und erst anhaken, wenn die Stunden übertragen sind.
4. Den `[[MISS]]`-Link am Ende der Notiz stehen lassen — er hält den Eintrag im Graph View an MISS gehängt.

```yaml
---
datum: 2026-12-02
stunden: 2
kategorie:
  - Write
eingetragen: false
---

## Erledigt
-

## Offen / nächstes Mal
-

---
[[MISS]]
```

In der Tabelle oben lassen sich `Stunden` und die Checkbox direkt anklicken — die Notiz muss man dafür nicht öffnen.
Ein Haken bei **Eingetragen** heißt: die Stunden stehen im offiziellen Arbeitszeitnachweis. Ohne Haken = noch offen.
Die Zeile **Sum** unter der Stunden-Spalte ist die Gesamtsumme, **Checked** zählt die schon eingetragenen Einsätze.
Die Spalte **Datum** lässt sich zum Filtern/Sortieren nutzen (Klick auf den Spaltenkopf).

## Verwandt

- [[MISS]] — Fach-Übersicht, Repo, Archiv
- [[Arbeitszeit-Eintrag]] — Vorlage für neue Einträge
