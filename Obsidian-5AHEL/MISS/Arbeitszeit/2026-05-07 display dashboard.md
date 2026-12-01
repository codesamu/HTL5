---
datum: 2026-05-07
stunden: 3
kategorie:
  - "code"
eingetragen: true
---

Things done:

- added exit button to [main.py](http://main.py) (camera control file)
- created a dashboard where you can start files without the need of a ssh connection from another machine

on test it didn’t correctly start other programms because the display gpio pins are used by the dashboard:

```bash
smartbin@smartbin:~/smartbin/display-cam-gui $ python dashboard.py
Initializing Dashboard...
Dashboard ready.
Launching /home/smartbin/smartbin/display-cam-gui/main.py...
Initialisiere SmartBin (Querformat 480x320)...
Hardware-Fehler: 'GPIO busy'
main.py finished. Returning to dashboard.
Launching /home/smartbin/smartbin/display-cam-gui/main.py...
Initialisiere SmartBin (Querformat 480x320)...
Hardware-Fehler: 'GPIO busy'
main.py finished. Returning to dashboard.
Launching /home/smartbin/smartbin/display-cam-gui/main.py...
Initialisiere SmartBin (Querformat 480x320)...
Hardware-Fehler: 'GPIO busy'
main.py finished. Returning to dashboard.
Launching /home/smartbin/smartbin/display-cam-gui/display-servos.py...
/usr/lib/python3/dist-packages/gpiozero/output_devices.py:1509: PWMSoftwareFallback: To reduce servo jitter, use the pigpio pin factory.See https://gpiozero.readthedocs.io/en/stable/api_output.html#servo for more info
  warnings.warn(PWMSoftwareFallback(
Initialisiere Servo Display...
Hardware-Fehler: 'GPIO busy'
display-servos.py finished. Returning to dashboard.
^C
Dashboard exiting.
```

Things to do:

- fix gpio error
- Make the dashboard a Service on the pi so it autostarts

---
[[MISS]]
