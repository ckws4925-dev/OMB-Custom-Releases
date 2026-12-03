#!/usr/bin/env python3
"""Check an ESP32 / ESP32-S3 pin map for known hazards.

  esp32_pin_check.py --chip esp32 LED=2 BTN=0 SDA=21 SCL=22 ADC=36 RELAY=12
  esp32_pin_check.py --chip esp32s3 --psram-octal LED=48 SDA=8 SCL=9 X=35

Exit code 1 if any ERROR is found. Data from Espressif datasheets/TRMs
(ESP32 v4.x, ESP32-S3 v1.x); re-check against the exact module datasheet.
"""
import argparse
import sys

RULES = {
    "esp32": {
        "flash": {6, 7, 8, 9, 10, 11},
        "input_only": {34, 35, 36, 37, 38, 39},
        "strapping": {0: "boot mode (LOW=download)", 2: "must be LOW/float for download",
                      5: "SDIO timing", 12: "MTDI: VDD_SDIO voltage — HIGH at boot can brick 3.3V flash boot",
                      15: "MTDO: boot log / timing"},
        "adc2_wifi": {0, 2, 4, 12, 13, 14, 15, 25, 26, 27},
        "uart0": {1, 3},
        "valid": set(range(0, 40)) - {20, 24, 28, 29, 30, 31},
    },
    "esp32s3": {
        "flash": {26, 27, 28, 29, 30, 31, 32},
        "octal_psram": {33, 34, 35, 36, 37},
        "input_only": set(),
        "strapping": {0: "boot mode", 3: "JTAG source", 45: "VDD_SPI voltage", 46: "boot mode / ROM log"},
        "adc2_wifi": set(range(11, 21)),
        "uart0": {43, 44},
        "usb": {19, 20},
        "valid": set(range(0, 22)) | set(range(26, 49)),
    },
}


def check(chip: str, pins: dict, psram_octal: bool = False, outputs=None) -> list:
    r = RULES[chip]
    outputs = outputs or set()
    issues = []
    seen = {}
    for name, gpio in pins.items():
        tag = f"{name}=GPIO{gpio}"
        if gpio in seen:
            issues.append(("ERROR", f"{tag} duplicates {seen[gpio]}"))
        seen[gpio] = name
        if gpio not in r["valid"]:
            issues.append(("ERROR", f"{tag} is not a bonded GPIO on {chip}"))
            continue
        if gpio in r["flash"]:
            issues.append(("ERROR", f"{tag} is used by SPI flash"))
        if psram_octal and gpio in r.get("octal_psram", set()):
            issues.append(("ERROR", f"{tag} is used by octal PSRAM (e.g. N16R8)"))
        if gpio in r["input_only"] and (name in outputs or name.upper().startswith(("LED", "RELAY", "OUT", "TX", "SCL", "SDA", "PWM"))):
            issues.append(("ERROR", f"{tag} is input-only (no output driver, no internal pull)"))
        if gpio in r["strapping"]:
            issues.append(("WARN", f"{tag} strapping pin: {r['strapping'][gpio]}"))
        if gpio in r["adc2_wifi"] and "ADC" in name.upper():
            issues.append(("WARN", f"{tag} is ADC2 — unusable while Wi-Fi is on; prefer ADC1"))
        if gpio in r["uart0"]:
            issues.append(("WARN", f"{tag} is UART0 (USB serial/flashing)"))
        if gpio in r.get("usb", set()):
            issues.append(("WARN", f"{tag} is native USB D-/D+"))
    return issues


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chip", choices=sorted(RULES), default="esp32")
    ap.add_argument("--psram-octal", action="store_true")
    ap.add_argument("pins", nargs="+", help="NAME=GPIO")
    ns = ap.parse_args(argv)
    pins = {k: int(v) for k, v in (p.split("=", 1) for p in ns.pins)}
    issues = check(ns.chip, pins, ns.psram_octal)
    for lvl, msg in issues:
        print(f"{lvl}: {msg}")
    if not issues:
        print("OK: no known hazards")
    return 1 if any(l == "ERROR" for l, _ in issues) else 0


if __name__ == "__main__":
    sys.exit(main())
