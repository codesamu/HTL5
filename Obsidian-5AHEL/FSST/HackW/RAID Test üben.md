---
tags:
  - fsst/hackw
---

# IT-Sicherheit – Test (RAID, IDS/IDPS, Social Engineering)

> Lernzettel: **angehakt = richtige Antwort**. Nicht angehakte Punkte sind Distraktoren.

## Frage 1 – RAID 5 mit HotSpare

Sie betreiben einen Festplattenverbund mit RAID 5 bestehend aus 15 × 1 TB SAS Festplatten mit einer Umdrehungsgeschwindigkeit von 15000 min⁻¹. Eine zusätzliche HotStandby-Festplatte ist vorhanden. Welche Aussagen sind richtig?

- [ ] a) RAID 5 Systeme kann man nur mit 3 Festplatten erstellen
- [ ] b) Dieser Festplattenverbund ist optimal gegen Ausfall geschützt, durch die Verwendung der HotStandby Festplatte
- [ ] c) RAID 5 Systeme sollten aus nicht mehr als 5 einzelnen Festplatten bestehen
- [ ] d) Die Kapazität des RAID 5 Systems mit HotStandby beträgt 15 TB netto
- [ ] e) Der Ausfall einer Festplatte wird durch den sofortigen Einsatz der HotStandby Festplatte kompensiert
- [ ] f) Die Kapazität des RAID 5 Systems mit HotStandby beträgt 14 TB netto


## Frage 2 – Hardware gegen Internet-Gefahren

Durch die ständige Netzwerkverbindung in das Internet entstanden zusätzliche Gefahren für den IT Betrieb. Wie würde diesen Gefahren mit Hardware begegnet?

- [ ] a) lokale Softwarefirewall
- [ ] b) IDS Intrusion Detection Systems
- [ ] c) IPS Intrusion Protection Systems
- [ ] d) Virenschutzsoftware
- [ ] e) singuläre Zentralsysteme
- [ ] f) Access-Lists auf ISO/OSI Layer 3 Switches
- [ ] g) Firewall

## Frage 3 – IoT-Geräte

Durch den Betrieb von IoT Geräten ergeben sich, zu den vielfältigen und Nutzen bringenden Einsatzgebieten, auch diverse Gefahren. Wie sollten Sie diesen Gefahren begegnen?

- [ ] a) das günstigste Gerät am Markt aussuchen, es hat die höchste Sicherheit und Qualität
- [ ] b) per NAT nahe am Router einrichten
- [ ] c) nach der Installation keine Konfigurationsänderungen mehr durchführen
- [ ] d) Periodische Überprüfung der Aktualität der eingesetzten Software / Firmware / BS
- [ ] e) Kontrolle der Netzwerk-Kommunikation auf Plausibilität
- [ ] f) Betrieb in einer demilitarisierten Zone

## Frage 4 – Apps und Berechtigungen (TikTok)

Am Beispiel der Mobiltelefon-App TikTok wurden diverse mögliche Bedrohungen für Mobiltelefone aufgezeigt. Welche Aussagen treffen zu?

- [ ] a) Die angeforderten Berechtigungen der Applikationen bei Installation sollten auf Plausibilität geprüft werden
- [ ] b) Die angeforderten Berechtigungen der Applikationen bei Installation sollten so großzügig wie möglich vergeben werden
- [ ] c) Die Betreiber der Downloadportale sind für die App-Sicherheit verantwortlich. Sicherheitsbedenken sind unbegründet
- [ ] d) Nicht mehr benötigte Apps sollte entfernt werden
- [ ] e) Die EULA sollte auf Weitergabe von Daten an Dritte überprüft werden
- [ ] f) Auf dem Mobiltelefon sollten nur notwendige Apps installiert sein

## Frage 5 – Online-Portale, DSGVO, EULA

Online Portale verschiedenster Anbieter mit unterschiedlichsten Funktionen dominieren die IT Arbeits- und Freizeitwelt. Welche Informationen sollten Sie als verantwortungsvoller Benutzer einholen und beachten?

- [ ] a) Die Verarbeitung von Nutzerdaten ist klar geregelt
- [ ] b) Die DSGVO oder US Privacy Law wird anerkannt
- [ ] c) Die EULA (End User License Agreement) informiert über Rechte und Pflichten des Portals und Benutzers
- [ ] d) Der Gerichtsstand für rechtliche Streitfragen ist auf der Webseite definiert

## Frage 6 – Welcher RAID-Level bei 4 × 1 TB SSD?

Ein Bekannter schwärmt von den Möglichkeiten der RAID Technologien. Er besitzt einen Festplattenverbund bestehend aus 4 Stück 1 TB SSD Festplatten und laut seinen Aussagen ist er optimal gegen Datenausfall geschützt. Er behauptet, die verfügbare Kapazität unter Windows 10 beträgt 3,63 TB mit NTFS. Welcher RAID Level ist laut Ihrer fachmännischen Einschätzung gewählt worden?

- [ ] a) RAID 010
- [ ] b) RAID 50
- [ ] c) RAID 10
- [ ] d) RAID 0+1
- [ ] e) RAID 6
- [ ] f) RAID 3
- [ ] g) RAID 5
- [ ] h) RAID 0

## Frage 7 – Vorteile von Host based IDS

Welche Vorteile bieten Host based IDS?

- [ ] a) Die Aktualität der Richtlinien und die Funktionalität wird durch den Benutzer kontrolliert
- [ ] b) Der Benutzer entscheidet selbst über die Einstellungen des IDS
- [ ] c) Das IDPS ist ungeachtet des Netzwerkstatus permanent aktiv
- [ ] d) Der Benutzer des Betriebssystems kann die lokale Konfiguration und Protokolle einsehen
- [ ] e) Das IDPS ist direkt am Ausgangspunkt der Kommunikation
- [ ] f) Die Kommunikationskontrolle wird nicht durch Verschlüsselung behindert
## Frage 8 – Hacker-Arten

Hacker werden in der IT Welt gefürchtet und bewundert. Welche Arten von Hackern kennen Sie?

- [ ] a) White Hat Hacker, für Datensicherheit und Fortschritt
- [ ] b) Rainbow Hacker, für Gleichberechtigung in der IT
- [ ] c) Red Hat Hacker, Betriebssystemhacker mit eigenem OS
- [ ] d) Black Hat Hacker, für die persönliche Bereicherung

## Frage 9 – Warum fehlten früher Schutzmechanismen?

In den Anfängen der IT Serversysteme wurden Schutzmechanismen weitgehend vernachlässigt. Mit welcher Begründung wurde auf diese Dinge verzichtet?

- [ ] a) garantierte Anonymität im Netzwerkzugriff durch VPN
- [ ] b) Daten wurden mittels Ausdruck auf Endospapier ausgetauscht
- [ ] c) proprietäre Netzwerkhardware
- [ ] d) IT Benutzerregelung mit zivilrechtlichen Strafen
- [ ] e) singuläre Zentralsysteme
- [ ] f) geschlossene Benutzergruppen
- [ ] g) proprietäre Kommunikationsprotokolle

## Frage 10 – Passive IDPS

Passive IDPS Systeme stellen eine kostengünstige Form der Kontrolle dar. Welche Aussagen treffen zu?

- [ ] a) Passive IDPS stören bei Defekt den Netzwerkverkehr nicht
- [ ] b) Die Leistung der verwendeten Hardware muß auf das zu untersuchende Netzwerk abgestimmt sein
- [ ] c) Die Leistung der verwendeten Hardware ist unabhängig vom Einsatzgebiet
- [ ] d) Das passive IDPS untersucht nur ausgesuchten Netzwerkverkehr
- [ ] e) Das passive IDPS untersucht den gesamten Netzwerkverkehr durch IGMP und BGP
- [ ] f) Passive IDPS Systeme stören bei Defekt den Netzwerkverkehr

## Frage 11 – RAID für Oracle RAC Cluster

Sie stehen vor dem Problem, den optimalen Festplattenverbund für eine Oracle Datenbank mit RAC Cluster Option zu konzipieren. Es kommt besonders auf die Optimierung der Lesegeschwindigkeit an. Für welche RAID Option entscheiden Sie sich?

- [ ] a) RAID 10
- [ ] b) RAID 30
- [ ] c) RAID 10 mit Duplexing und HotStandby
- [ ] d) RAID 0+1
- [ ] e) RAID 60
- [ ] f) RAID 10 mit HotStandby
- [ ] g) RAID 010
- [ ] h) RAID 50

## Frage 12 – Nachteile von Host based IDPS

Welche Nachteile ergeben sich durch den Betrieb von Host based IDPS?

- [ ] a) Die Kommunikationskontrolle wird nicht durch Verschlüsselung behindert
- [ ] b) Das IDPS System kann nicht entfernt werden
- [ ] c) Der Benutzer entscheidet selbst über die Einstellungen des IDPS
- [ ] d) Der Benutzer kann trotz unsicheren Systemstatus online arbeiten
- [ ] e) Die Aktualität der Richtlinien und die Funktionalität wird durch den Benutzer kontrolliert

## Frage 13 – BYOD absichern

Bring your own Device (BYOD) ist ein Schlagwort aus der Gegenwart und eine Herausforderung für Administratoren. Welche Schutzsysteme würden Sie für solche Geräte vorschlagen?

- [ ] a) Maximale Anzahl der Geräte auf 5 begrenzen
- [ ] b) Betrieb nur außerhalb der Arbeitszeiten erlauben
- [ ] c) Überprüfung des Patchstatus des Betriebssystems
- [ ] d) Betrieb in einer demilitarisierten Zone pro Gerät
- [ ] e) Überprüfung des Virenschutzes auf Aktualität

## Frage 14 – Was heißt RAID?

Die Abkürzung RAID steht für:

- [ ] a) Rapid Array of Implemented Disks
- [ ] b) Redundant Array of Independent Disks
- [ ] c) Recovery of Any Inexpensive Dat

## Frage 15 – RAID-Typen für Datensicherheit

Welche RAID Typen zur Datensicherheit sind möglich?

- [ ] a) RAID 1
- [ ] b) RAID 10
- [ ] c) RAID 1 mit Duplexing
- [ ] d) RAID 7+1
- [ ] e) RAID 30
- [ ] f) RAID 6
- [ ] g) RAID 05
- [ ] h) RAID 50
- [ ] i) RAID 0+1
- [ ] j) RAID 4
- [ ] k) RAID 06
- [ ] l) RAID 60
- [ ] m) RAID 3
- [ ] n) RAID 7
- [ ] o) RAID 0

## Frage 16 – Social Engineering

Social Engineering ist ein weitreichendes Problem beim IT Betrieb. Welche Aussagen treffen zu?

- [ ] a) Mittels Baiting oder Tailgating wird Malware implementiert
- [ ] b) Social Engineering wird durch Microsoft Defender erfolgreich verhindert
- [ ] c) Mittels Pretexting werden Opfer verleitet, Daten preiszugeben
- [ ] d) Water-Hole-Attacking und Phishing sind gebräuchliche Vorgehensweisen
- [ ] e) Personal mit Kundenkontakt ist ohne Schulung nicht auf solche Angriffe vorbereitet
- [ ] f) Social Engineering ist ein urbaner Mythos

## Frage 17 – Android 5.0 Lollipop

Ihr Android basiertes Smart Phone (Version 5.0 Lollipop) wird seit 2015 von Ihnen betrieben und pfleglich behandelt. Welche Aussagen treffen zu?

- [ ] a) Das Betriebssystem sollte dringend aktualisiert werden
- [ ] b) Eine Virenschutzapp samt Firewall kann den sicheren Betrieb ermöglichen
- [ ] c) Google würde den Benutzer aktiv informieren, sollte es für die eigenen Daten gefährlich werden
- [ ] d) Sofern man aufpasst kann nichts passieren
- [ ] e) Da der Support für Android 5 eingestellt wurde, ist der Betrieb als höchst unsicher einzustufen

## Frage 18 – RAID-Level bei 6 × 1 TB SSD

Sie sollen einen Festplattenverbund für optimale Kapazitätsausnutzung bei höchstmöglichem Schutz gegen Datenverlust konzipieren. Der Festplattenverbund besteht aus 6 Stück 1 TB SSD Festplatten. Welcher RAID-Level wählen Sie?

- [ ] a) RAID 0+1 mit 6 SSDs = 3 TB netto
- [ ] b) RAID 5 mit 5 SSDs und 1 HotStandby = 4 TB netto
- [ ] c) RAID 60 2x3 SSDs = 5 TB netto
- [ ] d) RAID 6 mit 6 SSDs = 4 TB netto
- [ ] e) RAID 6 mit 5 SSDs und 1 HotStandby = 4 TB netto
- [ ] f) RAID 0 mit 6 SSDs = 6 TB netto
- [ ] g) RAID 10 mit 6 SSDs = 2,5 TB netto
- [ ] h) RAID 50 mit 2x3 SSDs = 4 TB netto
- [ ] i) RAID 30 2x2 SSDs und 2 HotStandby = 6 TB netto


## Merkzettel

- **RAID 5**: mindestens 3, sinnvoll nicht mehr als 5–6 Platten; HotSpare geht von der Nettokapazität ab.
- **Kapazität**: RAID 0 = n, RAID 1 = n/2, RAID 5 = n−1, RAID 6 = n−2, RAID 10 = n/2 (jeweils × Plattengröße, minus HotSpare).
- **RAID-Ebenen mit Datensicherheit**: 1, 1 mit Duplexing, 3, 4, 6, 10, 30, 50, 60, 0+1 (nicht: RAID 0).
- **IDS vs. IPS**: IDS erkennt nur (passiv, stört den Verkehr nicht), IPS greift ein. Host based = direkt am Ausgangspunkt der Kommunikation, permanent aktiv, sieht Klartext trotz Verschlüsselung – aber der Benutzer kontrolliert Richtlinien und kann sie abschalten (das ist der Nachteil).
- **Gegenmaßnahmen Hardware**: Firewall, IPS, IDS, Access-Lists auf Layer-3-Switches, singuläre Zentralsysteme.
- **IoT / BYOD**: DMZ, Patch- und Firmware-Aktualität, Plausibilitätskontrolle der Netzwerkkommunikation.