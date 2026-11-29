---
tags:
  - labor/nas
---

- **Betriebssystemwahl:** Für ein NAS eignen sich z. B. **TrueNAS** oder **OpenMediaVault**. Sie bieten eine einfache Verwaltung von Festplatten, Benutzern und Freigaben. TrueNAS ist besonders für **ZFS** geeignet.
- **Festplatten:** Für ein NAS verwendet man am besten spezielle **NAS-Festplatten**, z. B. von Seagate IronWolf oder WD Red. Sie sind für den Dauerbetrieb ausgelegt. Die Größe hängt davon ab, wie viele Daten gespeichert werden sollen.
- **RAID:** RAID verbindet mehrere Festplatten, um **mehr Sicherheit oder Geschwindigkeit** zu erreichen.
  - **RAID 0:** schnell, aber kein Schutz bei Festplattenausfall
  - **RAID 1:** Daten werden gespiegelt → eine Festplatte darf ausfallen
  - **RAID 5:** mindestens 3 Festplatten → eine darf ausfallen
  - **RAID 6:** mindestens 4 Festplatten → zwei dürfen ausfallen
- **Filesystem:** Das Dateisystem organisiert die Daten auf den Festplatten. **ZFS** ist bei NAS-Systemen beliebt, weil es Datenintegrität prüft und Snapshots ermöglicht. **ext4** ist einfacher und wird ebenfalls häufig verwendet.
- Entschieden haben wir uns für TrueNAS auf Proxmox, mit Hardware von der Schule.

## Dateien

- [[Signitzer – NAS.pptx]] — Präsentation zum NAS-Konzept
