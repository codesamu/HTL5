---
tags:
  - dic/embedded-systems
---
## 1. Was ist ein eingebettetes System

### 1.1 Definition und typische Merkmale

Ein Embedded System (ES) ist für eine bestimmte technische Aufgabe ausgelegt und weist folgende Merkmale auf:

- spezialisierte Funktion
- enge Kopplung HW + Software/FW
- Verarbeitung von (Sensor-)Eingangsdaten
- Kommunikation über komplexe Schnittstelle

Typischer / möglicher Aufbau:

*(Bild: Aufbau eines Embedded Systems – im Notion-Original ansehen)*

Kette: Eingabe → Verarbeitung → Ausgabe

Gegenstück eines ES: General Purpose System, Self-Contained System

---

Ein ES muss nicht zwangsläufig ein eigenständiges Gerät sein, es kann auch nur ein Modul oder ein Teilsystem eines größeren, komplexen Systems sein.

### 1.2 Typische Einsatzgebiete

ES findet man heutzutage in vielen Bereichen:

- **Automobiltechnik:** Motorsteuerung, Airbag-Steuerungssystem, Fahrassistenzsysteme, …
- **Industrie u. Automatisierung:** Maschinensteuerung, Antriebstechnik, Robotik, smarte Sensoren
- **Kommunikationstechnik:** Router, Switch, VoIP-Telefonie, …
- **Haushalts- u. Unterhaltungselektronik:** intelligente Waschmaschine, Kühlschrank, DAB+ Radioempfänger, Spielekonsole (alt), …
- **Medizintechnik:** Patientenmonitore, Diagnosegeräte
- **Gebäudeinformation:** Zugangssysteme, Beleuchtungssteuerung, Heizungsregelung, …
- **Verkehr u. Infrastruktur:** Fahrkartenautomat, Verkehrsleitsysteme, Ladeinfrastruktur
- **Luft u. Raumfahrt:** Avionik, Satellitensysteme, …

Verarbeitet ein ES sowohl analoge als auch digitale Signale, spricht man von einem **hybriden System**.

Ein reaktives System reagiert fortlaufend auf Ereignisse und Zustandsänderungen und lässt sich daher gut als Automat modellieren.

### 1.3 Abgrenzung zu General-Purpose-System

General-Purpose-Systeme sind nicht für eine einzelne Aufgabe optimiert, sondern sollen möglichst universell einsetzbar sein. Der Benutzer kann unterschiedliche, auch ursprünglich nicht vorgesehene Anwendungen ausführen (→ Software, Apps installieren).

Bsp: Desktop-PC, Notebooks, Smartphones

## 2. Anforderungen an ES

ES werden häufig unter deutlich strengeren Anforderungen entwickelt, wie …

### Zuverlässigkeit (Reliability)

Beschreibt die Wahrscheinlichkeit, dass ein System während eines bestimmten Zeitraums fehlerfrei arbeitet.

### Wartbarkeit (Maintainability)

Beschreibt, wie einfach bzw. wie schnell ein ausgefallenes System wieder in einen funktionsfähigen Zustand gebracht werden kann.

### Verfügbarkeit (Availability)

Beschreibt, mit welcher Wahrscheinlichkeit bzw. zu welchem Zeitanteil ein System betriebsbereit und funktionsfähig ist.

Hohe Zuverlässigkeit und hohe (gute) Wartbarkeit führen zu einer hohen Verfügbarkeit.

MTBF: Mean Time Between Failure
MTTR: Mean Time To Repair

### Effizienz und Ressourcen

ES müssen häufig mit begrenzten Ressourcen auskommen, wichtige Aspekte sind:

- **Energieverbrauch:** vor allem bei mobilen u. batteriebetriebenen Geräten, aber auch bei netzbetriebenen Systemen (→ Leistungsaufnahme, Verlustleistung, Kühlung)
- **Speicherbedarf / Codegröße:** Programmspeicher u. RAM stehen häufig nur begrenzt zur Verfügung. In der Regel keine Festplatten, Online-Speichermöglichkeit; d. h. Flash meist nur für aktuelle Version + Firmware-Upgrade ausgelegt. Der Compiler kann Code nach Geschwindigkeit oder Codegröße optimieren.
- **Rechenleistung / Laufzeiteffizienz:** Benötigte Funktionalität soll mit möglichst geringem Rechenaufwand umgesetzt werden.
  - Geringer Stromverbrauch
  - Geringere Kosten
- **Baugröße / Gewicht**
- **Kosten**

Bei ES steht häufig nicht die maximal mögliche Rechenleistung im Vordergrund. Entscheidend ist viel mehr, HW-Komponenten zu wählen, die die geforderte Aufgabe mit möglichst geringem Ressourcen-, Energie- und Kostenaufwand zuverlässig erfüllt.

ES werden für eine vorgesehene Aufgabe dimensioniert. Würde man zusätzliche Funktionen/Erweiterungen zulassen, würde dies die Verlässlichkeit des Systems verringern, da zusätzliche Rechenzeit, Speicher, … andere Ressourcen beansprucht werden; wären auch zusätzliche potentielle Fehlerquellen.

### Echtzeitverhalten

Bei vielen ES reicht es nicht aus, dass ein Ergebnis korrekt berechnet wird, es muss auch zusätzlich innerhalb einer vorgegebenen Zeit zur Verfügung stehen.

Entscheidend ist dabei nicht, dass ein System besonders schnell arbeitet, sondern dass die geforderte Reaktionszeit vorhersehbar und einhaltbar ist.

Bsp:

- Ein Airbag-Steuergerät muss innerhalb einer festgelegten Zeit auf einen erkannten Unfall reagieren.
- Bei einer Audiowiedergabe müssen Daten rechtzeitig bereitstehen, damit keine hörbaren Unterbrechungen entstehen.

Je nachdem, welche Folgen eine Überschreitung dieser Zeitgrenze hat, unterscheidet man zwischen:

**Harte Echtzeit (hard Real-Time)**
vorgegebene Zeit **MUSS** eingehalten werden, wird sie überschritten, kann das System gefährlich reagieren und ernsthaften Schaden anrichten
→ Airbag-Steuerung, → Tempomat

**Weiche Echtzeit (Soft Real-Time)**
eine Überschreitung der Zeitgrenze ist **UNERWÜNSCHT**, führt aber nicht unmittelbar zu einem Systemversagen. Die Qualität der Funktion kann sich verschlechtern.
→ Audio- und Videowiedergabe

Echtzeit bedeutet nicht „möglichst schnell", sondern rechtzeitig.

Die Einhaltung der geforderten Reaktionszeit darf nicht statistisch begründet werden. Für die Beurteilung ist die maximal mögliche Reaktionszeit von Bedeutung (KEINE Mittel- oder Durchschnittswerte).

Die maximal zulässige Zeit bis zur Reaktion wird häufig als **Deadline** bezeichnet.

### Safety & Security

**Safety** = funktionale Sicherheit: Schutz vor Menschen, Umwelt, Sachwerten, …

**Security** = IT-Sicherheit: Schutz des Systems und seiner Daten vor unbefugtem Zugriff, Manipulation oder Angriffen

### Rechtliche Anforderungen an Cybersecurity

Moderne ES sind häufig vernetzt und verwenden Schnittstellen wie WLAN, Bluetooth, Zigbee, LoRa oder Mobilfunk. Damit ergeben sich neben den technischen Anforderungen zunehmend auch gesetzliche Vorgaben zur Cybersecurity.

Für ES sind insbesondere folgende EU-Regelwerke relevant:

- **Cyber Resilience Act (CRA)**
  - legt grundlegende Cyber-Security-Anforderungen für Produkte mit digitalen Elementen fest. Hersteller müssen Cybersecurity bereits bei Entwicklung und Herstellung berücksichtigen und Schwachstellen während des vorgesehenen Supportzeitraums behandeln. Seit 11. September 2026 gelten bereits Meldepflichten für Schwachstellen und schwerwiegende Sicherheitsvorfälle; restliche Vorgaben des CRA ab 11. Dezember 2027.
- **NIS 2**
  - Unternehmen u. Organisationen in kritischen Sektoren
  - Verpflichtung zu Cybersecurity-Risikomanagement
  - Verpflichtung zur Meldung von Sicherheitsvorfällen
- **Radio Equipment Directive (RED)**
  - betrifft Funkanlagen (WLAN, Zigbee, …) und beinhaltet die Cybersecurity-Anforderungen, unter anderem zum Schutz (personenbezogene Daten, Betrug, …)
  - Die RED-Security-Anforderungen werden mit 11. Dezember 2027 aufgehoben → CRA.

Mit einem ESP lässt sich einfach ein Projekt mit Bluetooth oder WLAN im Unterricht realisieren. Wird jedoch daraus ein kommerzielles Produkt, so sind die **REGULATORISCHEN VORGABEN ZWINGEND** einzuhalten.

---
gefehlt

---


