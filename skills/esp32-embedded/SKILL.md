---
name: esp32-embedded
description: Use whenever a request mentions ESP32, ESP32-S3, ESP8266, Arduino, a GPIO/pin choice, sensor wiring, firmware, serial/baud or embedded IoT — run its pin-map checker (flash, strapping, input-only, ADC2+Wi-Fi, octal PSRAM) before approving any pin, then power budget, build steps and a bench test plan.
---

# ESP32 / Embedded

## Workflow
1. **Confirm the exact board** (module + flash/PSRAM, e.g. ESP32-S3 N16R8, DevKitC-1). Ask if unknown — it changes usable pins.
2. **Pin map → run the checker** before handing over any wiring:
   ```bash
   python3 scripts/esp32_pin_check.py --chip esp32s3 --psram-octal LED=48 SDA=8 SCL=9
   ```
   ERROR = must change. WARN = explain in the answer.
3. **Power**: sum worst-case currents (Wi-Fi TX peaks ~350–500 mA on ESP32), check regulator dissipation with `circuit-design-check` (`ldo`). 3.3 V logic only — level-shift 5 V signals.
4. **Wiring diagram**: table `Part pin → ESP32 GPIO → note`, plus ASCII/arrow diagram.
5. **Firmware**: Arduino-ESP32 core 3.x API (`ledcAttach`, not `ledcSetup`); non-blocking `millis()` loops; print a boot banner with version and baud.
6. **Build check**: if `arduino-cli` / PlatformIO is available, compile. Otherwise say "not compiled".
7. **Test plan**: bench steps with expected serial output and pass/fail per step.

## Known pitfalls
See `references/esp32-pins.md` (read when choosing pins or debugging boot/serial issues).

## Report
Separate: checked by script · compiled · tested on real board (usually ❌ — the user must run it).
