---
name: circuit-design-check
description: Use whenever a request involves picking or checking a component value or circuit — LED/current-limit resistor (E24), voltage divider, RC filter, wire drop, LDO heat, schematic/PCB review (KiCad, EasyEDA, LTspice) — and compute with its script so the value, equation and units are verified, not guessed.
---

# Circuit Design Check

## Workflow
1. State assumptions (supply, tolerances, temperature, load).
2. Compute with the script — never guess values:
   ```bash
   python3 scripts/circuit_calc.py led --vs 5 --vf 2.0 --if 0.02
   python3 scripts/circuit_calc.py divider-for --vin 5 --vout 3.3 --r2 20000
   python3 scripts/circuit_calc.py rc --r 10000 --c 1e-6
   python3 scripts/circuit_calc.py wire-drop --i 2 --length 1.5 --awg 22
   python3 scripts/circuit_calc.py ldo --vin 5 --vout 3.3 --i 0.5
   ```
3. Show the equation, numbers with units, and a sanity check (order of magnitude, power rating).
4. Give a pin-to-pin connection table and an ASCII/arrow diagram.

## Review checklist (schematic / PCB)
- Every IC has decoupling (100 nF close to pin + bulk 10 µF per rail).
- Logic levels match (3.3 V vs 5 V); no back-powering through I/O.
- Reverse-polarity and over-current protection on external power input.
- Pull-ups on I²C (typ. 4.7 kΩ @100 kHz), open-drain lines, reset/EN.
- Resistor/LED/regulator power ≤ 50 % of rating; regulator thermals: Tj = Ta + P·RθJA.
- Trace width for current (IPC-2221) on PCB; ground return path short; antenna keep-out.
- KiCad: run ERC + DRC, 0 errors before export; EasyEDA: run DRC.
- LTspice: simulate worst case (min/max supply, tolerances) when timing or stability matters.

## Report
Mark results **calculated** vs **simulated** vs **measured**. Ask the user to measure the critical node before powering expensive parts.
