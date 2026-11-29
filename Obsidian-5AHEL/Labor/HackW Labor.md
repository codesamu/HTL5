---
tags:
  - labor/netzwerk
---

Aufbau:

*(Bild: Aufbau – im Notion-Original ansehen)*

## VMs aufsetzen

**Ubuntu:** 4 GB RAM, LAN-Segment als Netzwerk

**pfSense:** 1 GB RAM, LAN-Segment als LAN, Bridge als WAN (10.255.255.23 bekommen)

### Config pfSense

- DHCP enable + Pool einrichten
- Adressen im LAN: 192.168.3.x
- Virtuelle WAN-IP: 10.255.255.123

*(Bild: pfSense Konfiguration – im Notion-Original ansehen)*

### Config Ubuntu

DNS-Server-Adresse: 10.255.255.254

---

## NAT/PAT

Port 8000 bei Port Forward:

*(Bild: Port Forward 8000 – im Notion-Original ansehen)*

Port 8001 bei 1:1:

*(Bild: 1:1 NAT 8001 – im Notion-Original ansehen)*

Firewall-Regeln:

*(Bild: Firewall Rules – im Notion-Original ansehen)*

---

## 2 Server einrichten (Port 8000 & 8001)

Python mit Service:

```bash
mkdir -p ~/webserver/port8000
mkdir -p ~/webserver/port8001

echo "Willkommen auf Port 8000" > ~/webserver/port8000/index.html
echo "Willkommen auf Port 8001" > ~/webserver/port8001/index.html
```

```bash
cd ~/webserver/port8000
python3 -m http.server 8000

cd ~/webserver/port8001
python3 -m http.server 8001
```

```bash
sudo nano /etc/systemd/system/webserver-8000.service

[Unit]
Description=Webserver auf Port 8000
After=network.target

[Service]
Type=simple
User=YOUR_USERNAME
WorkingDirectory=~/webserver/port8000
ExecStart=/usr/bin/python3 -m http.server 8000 --bind 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Gleiche Unit für 8001:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now webserver-8000
sudo systemctl enable --now webserver-8001
```

> [!note] Hinweis zum Export
> Das Notion-Original ist länger als das, was in einem Rutsch exportiert werden konnte; dieser Abschnitt endet hier. Der Rest (weitere Schritte zur Konfiguration) steht im Original: [HackW Labor in Notion](https://app.notion.com/p/3e962c2b0df980feab25efe599cb7208)
