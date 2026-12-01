---
tags:
  - mtrs/test-1
  - mtrs/sensorik
  - mtrs/optische-sensoren
---
Zusammenfassung von `Dateien/015_Präsentation_optischeSensoren_PSD_CCD_3Klasse_MTRS.pdf` (19 Folien, Prof. Eibl). Quelle: Schiessle, *Industriesensorik*.

**Lernziele:** Was sind optische Sensoren, wie funktionieren sie, welche Arten gibt es, wo werden sie verwendet?

## 1. Positionsempfindliche Photodioden (PSD)

**Anwendung:** Positionserfassung von Werkstücken in Werkzeugmaschinensteuerung und Robotik.
**PSD = Position Sensitive Detector**; man unterscheidet **segmentierte** und **nicht segmentierte** (Lateraleffekt-)Photodioden.

**Warum PSD trotz CCD-Zeilen/Bildsensoren?** Geringerer technischer Sekundäraufwand → kleinere Gesamtkosten.

### Lateraleffekt-PSD
- Eine zusammenhängende Photodiode; der Photostrom teilt sich auf die Elektroden auf. Aus dem **Verhältnis der Teilströme** folgt die Position des Lichtflecks (Schwerpunkt der Beleuchtung).
- Messtechnische Eigenschaften und Sensorelektronik: Auswertung über Stromverhältnis, sehr gute Linearität, hohe Auflösung, kurze Ansprechzeit.

### Segmentierte PSD
- **Getrennte p-Zonen** auf einem **gemeinsamen n-leitenden Grundsubstrat**.
- Bauformen: **Quadranten-, Zeilen-, Ring- oder Flächensensoren** (Diodenarrays).

### Nachteil beider PSD-Typen
- Sie können **nicht zwischen direktem und reflektiertem Licht** unterscheiden.
- Fallen **zwei** Lichtstrahlen auf die PSD, wird **der Schwerpunkt** beider Messwerte ausgegeben (nicht beide Punkte getrennt).

### Anwendungen
Laser-Ausrichtungssysteme (Position eines Referenz-Laserstrahls), Brückenbau bis optische Bänke, berührungslose Messung von Membranbewegungen (Mikrofone, Lautsprecher, Druck- und Beschleunigungssensoren), Füllstandsmessung in Treibstofftanks. Messung auch bei sehr tiefen Temperaturen (bis flüssiger Stickstoff) → **IR-Optik**.

## 2. Bildsensoren (CCD, CMOS)

**CCD = Charged-Coupled-Devices** („ladungsgekoppeltes Bauteil“)
- Eine **Kette von Kondensatoren**; die Ladungsverschiebung wird durch **mindestens 2 überlappende Taktsignale** gesteuert → Verschiebung erfolgt **elektrostatisch** (ladungsgekoppelt).

**Super-CCD** – Fujifilm, Weiterentwicklung des CCD für Digitalkameras.

**CMOS-Sensor**
- Halbleitersensor zur Lichtmessung, basiert ebenfalls auf dem **inneren photoelektrischen Effekt**.
- In **CMOS-Technologie** gefertigt → viele Funktionen **im Sensorchip** integrierbar: Belichtungskontrolle, Kontrastkorrektur, **Analog-Digital-Wandlung**.

### CCD-Bildsensor — Aufbau
- Halbleitersensor aus **MOS-Photodioden** auf Siliziumsubstrat
- **zeilen- oder matrixförmige** Anordnung
- erfasst das **gesamte Spektrum gleichzeitig**
- spektrale Empfindlichkeit **400…1000 nm** (inkl. IR)
- beschreibt ein Bild als **Intensitätsverteilung** des Lichts
- übliche Wahl für Bildsensoren in Videokameras

### Messtechnische Eigenschaften (CCD)
- Aufwendige digitale Signalverarbeitung zur Erkennung des optischen **Schwerpunkts**
- für Pixel wird viel **Zeit** benötigt
- dynamische Eigenschaften messtechnisch **begrenzt**
- **„Blooming“**: Überschattung benachbarter Pixel (tritt bei CMOS nicht mehr auf)
- **Vorteil:** Speichern des erfassten Lichts → gut bei **geringer Lichtintensität** und **statischen** Bildern

### Anwendungen
Automatisierungstechnik: Fertigungssteuerung (**CAM**) und Qualitätsüberwachung (**CAQ**), Roboter und Kontrollsysteme.

## 3. CCD-Farbsensor

- CCD-Sensoren liefern normalerweise nur **Grauwerte**.
- In teureren Videokameras: **Prismenblock** – rotes und blaues Licht wird ausgespiegelt, **grünes geht durch**.
- Dadurch sind **3 CCD-Chips** nötig.
- Der Prismenblock muss **hochpräzise** sein, sonst unscharfe Bilder oder **farbige Ränder**.

## 4. Merksätze

- **PSD** = analoge Positionsmessung über Stromverhältnis → billig, schnell, aber **nur ein Schwerpunkt** (kein Mehrpunkt).
- **CCD** = Ladungstransport durch Taktsignale, gut bei schwachem/statischem Licht, **Blooming**-Gefahr.
- **CMOS** = integrierte Signalverarbeitung, kein Blooming.
- Farbe mit CCD nur über **Prismenblock + 3 Chips**.
