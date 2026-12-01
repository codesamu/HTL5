---
datum: 2026-05-10
stunden: 1
kategorie:
  - "code"
eingetragen: true
---

Things done:

- fixed GPIO busy error by using a different library
- created Service for autostart and restart after crash

### Service

**Create**

```bash
sudo nano /etc/systemd/system/smartbin.service
```

```bash
[Unit]
Description=SmartBin Python Service
After=network.target

[Service]
Type=simple
User=smartbin
WorkingDirectory=/home/smartbin/smartbin/display-cam-gui
ExecStart=/usr/bin/python3 /home/smartbin/smartbin/display-cam-gui/dashboard.py
Restart=always
RestartSec=5
Environment="PYTHONUNBUFFERED=1"

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable smartbin.service
sudo systemctl start smartbin.service
```

**Check**

```bash
systemctl status smartbin.service
```

```bash
journalctl -u smartbin.service -f
```

---
[[MISS]]
