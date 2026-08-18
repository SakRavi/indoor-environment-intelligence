# IEI VERSION HISTORY

INDOOR-ENVIRONMENT-INTELLIGENCE development history and roadmap.

---

## Current development series

### v0.0.0 — Initial project structure

Status: IN PROGRESS

- [✅] Initial repository structure.
- [✅] Python source structure.
- [✅] ESP USB node detection tool.
- [✅] Local node identification registry.
- [✅] MAC-based node identification structure.
- [✅] Base README.
- [  ] Initial firmware directory structure.
- [  ] Base project documentation review.
- [  ] Initial `.gitignore` review.
- [  ] Initial repository cleanup before first development milestone.

---

### v0.0.1 — Node identification layer

Status: PLANNED

- [  ] Consolidate `detect_nodes_esp_usb.py`.
- [  ] Detect connected ESP serial devices.
- [  ] Obtain serial port information.
- [  ] Identify ESP chip.
- [  ] Obtain node MAC address.
- [  ] Match detected MAC against `nodes_id.json`.
- [  ] Handle unknown nodes.
- [  ] Normalize node metadata.
- [  ] Controlled detection errors.

---

### v0.0.2 — ESP preparation system

Status: PLANNED

- [  ] Create ESP preparation tool.
- [  ] Use detected node information.
- [  ] Validate supported ESP chip.
- [  ] Erase ESP flash when explicitly requested.
- [  ] Install MicroPython firmware.
- [  ] Confirm successful MicroPython boot.
- [  ] Keep destructive preparation separate from normal firmware updates.
- [  ] Controlled preparation errors.

---

### v0.0.3 — Temperature and humidity firmware

Status: PLANNED

Create initial firmware:

`firmwares/esp_temp_hum/`

Target components:

- [  ] `boot.py`.
- [  ] `main.py`.
- [  ] `config.py`.
- [  ] SHT31 sensor module.
- [  ] I2C initialization.
- [  ] RGB LED module.
- [  ] Wi-Fi module.
- [  ] Node status module.
- [  ] Utility/logging module.
- [  ] ESP32-C3 physical hardware test.

Initial hardware:

- ESP32-C3.
- SHT31.
- RGB status LEDs.
- I2C SDA GPIO 8.
- I2C SCL GPIO 9.

---

### v0.0.4 — Firmware loader

Status: PLANNED

- [  ] Create `firmware_loader.py`.
- [  ] Select firmware family.
- [  ] Obtain detected ESP information.
- [  ] Upload firmware directory to MicroPython filesystem.
- [  ] Preserve MicroPython installation during normal updates.
- [  ] Support complete firmware upload.
- [  ] Support firmware file updates.
- [  ] Reboot node after installation.
- [  ] Verify firmware startup.
- [  ] Controlled upload errors.

---

### v0.0.5 — Node communication layer

Status: PLANNED

- [  ] Wi-Fi connection.
- [  ] Controlled Wi-Fi reconnection.
- [  ] Node IP information.
- [  ] Node MAC information.
- [  ] Wi-Fi RSSI information.
- [  ] HTTP service.
- [  ] `/status.json` endpoint.
- [  ] Standardized node JSON response.
- [  ] SHT31 temperature output.
- [  ] SHT31 humidity output.
- [  ] Node uptime.
- [  ] Node health information.

---

### v0.0.6 — Node collector

Status: PLANNED

- [  ] Discover configured IEI nodes.
- [  ] Request node status data.
- [  ] Validate JSON responses.
- [  ] Configurable acquisition interval.
- [  ] Continuous collection loop.
- [  ] Safe collector start.
- [  ] Safe collector stop.
- [  ] Handle unavailable nodes.
- [  ] Controlled reconnection.
- [  ] Prevent duplicate collector loops.

---

### v0.0.7 — Data persistence

Status: PLANNED

- [  ] Define environmental snapshot structure.
- [  ] Add acquisition timestamp.
- [  ] JSON snapshot storage.
- [  ] SQLite database.
- [  ] Database schema.
- [  ] Snapshot insertion.
- [  ] Query historical records.
- [  ] Controlled database errors.

---

### v0.0.8 — Logging and testing system

Status: PLANNED

- [  ] Central logging layer.
- [  ] Node discovery tests.
- [  ] Configuration tests.
- [  ] Firmware tooling tests.
- [  ] Collector tests.
- [  ] JSON validation tests.
- [  ] Database tests.
- [  ] Modular component tests.
- [  ] Central test runner.
- [  ] Complete test execution command/script.

---

### v0.0.9 — Initial PySide6 interface

Status: PLANNED

- [  ] Main application window.
- [  ] Classic desktop-style interface.
- [  ] Node list.
- [  ] Node connection/status display.
- [  ] Temperature display.
- [  ] Humidity display.
- [  ] Collector controls.
- [  ] Node health information.
- [  ] Firmware management entry point.
- [  ] Collector execution outside the GUI thread.

---

## v0.1.0 — First functional Alpha

Status: PLANNED

Target requirements:

- [  ] Automatic identification of registered ESP nodes.
- [  ] ESP preparation workflow.
- [  ] Reusable MicroPython firmware structure.
- [  ] Functional temperature/humidity ESP32-C3 node.
- [  ] Firmware installation and update workflow.
- [  ] Standardized JSON node communication.
- [  ] Continuous environmental data collector.
- [  ] Persistent data storage.
- [  ] Basic PySide6 interface.
- [  ] Controlled errors and central logging.
- [  ] Basic automated tests.
- [  ] Updated project documentation.

`v0.1.0` will represent the first usable Alpha version of IEI.

---

## Future development areas

After the first Alpha:

- Additional temperature and humidity nodes.
- Indoor air-quality sensors.
- CO2 monitoring.
- Atmospheric pressure.
- Particulate matter monitoring.
- Outdoor meteorological stations.
- Additional ESP and microcontroller firmware families.
- Environmental alerts.
- Historical analysis.
- Automation rules.
- Remote node management.
- OTA/update mechanisms.
- Advanced data visualization.
- Intelligent environmental analysis.
- Future machine-learning applications.

---

## Versioning rule

IEI uses development versions below `1.0.0`.

- `0.0.x`: individual modules and internal development milestones.
- `0.1.0`: first usable Alpha.
- `0.x.0`: relevant development-stage feature releases.
- `1.0.0`: future stable release.

A version number is increased when a functional milestone is completed,
tested, documented, and committed.

Not every internal commit requires a new version number.