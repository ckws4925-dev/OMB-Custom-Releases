---
name: rf-link-budget
description: RF and wireless link calculations — free-space path loss, link budget and margin, LoRa sensitivity by SF/BW, max range, Fresnel zone clearance — for LoRa (AS923 Thailand), Wi-Fi 2.4/5 GHz, BLE and other ISM links. Use for antenna, range, RSSI, link margin, LoRa settings, or telecom wireless coursework.
---

# RF Link Budget

## Workflow
1. Collect: frequency, Tx power, antenna gains, cable/connector loss, Rx sensitivity (or SF/BW), distance, required margin (default 10 dB; 15–20 dB urban/NLOS).
2. Compute with the script:
   ```bash
   python3 scripts/link_budget.py lora-sens --sf 12 --bw-khz 125
   python3 scripts/link_budget.py budget --f-mhz 923 --d-km 2 --ptx-dbm 14 --gtx-dbi 2 --grx-dbi 2 --loss-db 3 --sens-dbm -137
   python3 scripts/link_budget.py max-range --f-mhz 923 --ptx-dbm 14 --gtx-dbi 2 --grx-dbi 2 --loss-db 3 --sens-dbm -137 --margin-db 15
   python3 scripts/link_budget.py fresnel --f-mhz 923 --d-km 2
   ```
3. Show equations: FSPL = 20log₁₀(d_km) + 20log₁₀(f_MHz) + 32.44; Prx = Ptx + Gt + Gr − L − FSPL; S_LoRa = −174 + 10log₁₀(BW) + NF + SNR_req.
4. State that free-space is an upper bound; for real links add terrain/building loss or use log-distance/Okumura-Hata.

## Thailand notes
- LoRa: AS923 (920–925 MHz). Check current NBTC limits for EIRP/duty before final design — regulations change; cite the source.
- Wi-Fi 2.4 GHz channels 1–13.

## Report
Calculated vs measured RSSI/SNR; recommend a field test with logged RSSI at known distances.
