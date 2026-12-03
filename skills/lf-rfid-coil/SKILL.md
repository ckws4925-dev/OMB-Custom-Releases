---
name: lf-rfid-coil
description: Design and check 125 kHz / 134.2 kHz LF RFID reader antennas and LC tanks — resonant capacitor for a coil, coil inductance (circular/rectangular, Wheeler), turns needed for a target µH, Q and bandwidth, and coil current/voltage at resonance. Use for EM4100/T5577/HDX readers, custom LF front-ends (FP V2 LF-B), iButton-adjacent work, or "ขดลวด 125k กี่รอบ".
---

# LF RFID Coil

## Workflow
1. Get: frequency (125 kHz default), coil shape and size (mm), wire diameter, target L (typ. 345–750 µH for EM4095/half-bridge drivers), series R if measured.
2. Run:
   ```bash
   python3 scripts/lf_coil.py cap --f-khz 125 --l-uh 345          # resonant C
   python3 scripts/lf_coil.py circ --d-mm 40 --wire-mm 0.2 --turns 60   # inductance of circular coil
   python3 scripts/lf_coil.py rect --w-mm 40 --h-mm 25 --wire-mm 0.2 --turns 60
   python3 scripts/lf_coil.py turns --d-mm 40 --wire-mm 0.2 --l-uh 345
   python3 scripts/lf_coil.py q --f-khz 125 --l-uh 345 --r-ohm 12
   ```
3. Equations: f₀ = 1/(2π√LC); circular (multilayer-ish loop) L ≈ N²·µ₀·R·[ln(8R/a) − 2]; Q = 2πfL/R; BW = f₀/Q.
4. Pick C from E12/E24 + parallel trim; use C0G/NP0 caps (stable). Q 20–40 is typical; too high → detuning sensitivity and slow data edges (ASK 125 kHz/32 or /64).

## Checks
- Detuning by nearby metal/battery/ground plane: keep coil ≥ 5–10 mm from metal or retune in-enclosure.
- Coil voltage at resonance = Q × drive → can reach 50–150 Vpp: check capacitor voltage rating.
- Driver current limit (EM4095 ≈ 250 mA peak).

## Report
Calculated L/C vs LCR-meter measurement; tune by observing amplitude at the demod pin with a scope.
