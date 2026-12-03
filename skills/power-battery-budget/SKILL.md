---
name: power-battery-budget
description: Battery and power budget for portable/IoT devices — average current from duty cycles (active/sleep/TX), runtime from mAh with derating, Li-ion charge time, regulator efficiency (LDO vs buck), and USB/solar sizing. Use for ESP32/LoRa/handheld gadgets (FP V2, sensor nodes), "แบตอยู่ได้กี่ชั่วโมง", sleep current, or picking a battery/charger.
---

# Power & Battery Budget

## Workflow
1. List every load state: current (mA) and time share or duration per cycle. Use datasheet *typical* and *max*; compute both.
2. Run the script:
   ```bash
   python3 scripts/power_budget.py avg --states "active:80:2" "tx:120:0.2" "sleep:0.015:57.8"   # name:mA:seconds per cycle
   python3 scripts/power_budget.py runtime --mah 1000 --avg-ma 3.2 --derate 0.8
   python3 scripts/power_budget.py charge --mah 1000 --ic-ma 500
   python3 scripts/power_budget.py reg --vin 3.7 --vout 3.3 --iout 0.25 --eff 0.9
   ```
3. Show equations: I_avg = Σ(Iₖ·tₖ)/Σtₖ ; t = C·derate / I_avg ; LDO P = (Vin−Vout)·I ; buck Iin = Vout·Iout/(η·Vin).
4. Derating default 0.8 (aging, temperature, cutoff voltage). Li-ion CC/CV ≈ 1.2–1.5 × C/I_charge.

## Checks
- LDO dropout: Vin_min (Li-ion ≈ 3.3–3.5 V near empty) must exceed Vout + dropout — flag when not.
- ESP32 Wi-Fi TX peaks ≈ 300–500 mA: bulk capacitor + regulator peak rating.
- Sleep current budget includes regulator Iq, divider leakage and LEDs.

## Report
Typical vs worst-case runtime; which state dominates; what to measure (USB power meter / µCurrent) to confirm.
