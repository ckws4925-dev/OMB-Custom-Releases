---
name: telecom-calc
description: Telecom and signals quick math — dBm/mW/W and dB conversions, SNR, Shannon capacity, Nyquist rate, ADC quantization SNR/ENOB, thermal noise floor, bit rate from symbol rate and modulation order, and wavelength/antenna length. Use for communication-engineering coursework, Wi-Fi/LoRa/ADC questions, or sanity-checking numbers in a lab report.
---

# Telecom Calc

## Commands
```bash
python3 scripts/telecom.py dbm --mw 100            # or --dbm 20
python3 scripts/telecom.py shannon --bw-hz 20e6 --snr-db 25
python3 scripts/telecom.py noise --bw-hz 125e3 --nf-db 6
python3 scripts/telecom.py adc --bits 12 [--vref 3.3]
python3 scripts/telecom.py bitrate --baud 1e6 --m 16 [--code-rate 0.75]
python3 scripts/telecom.py wave --f-mhz 923
```

## Equations (show them in answers)
- P(dBm) = 10·log₁₀(P/1 mW); dB ratio = 10·log₁₀(P₂/P₁) = 20·log₁₀(V₂/V₁)
- C = B·log₂(1 + SNR)
- N(dBm) = −174 + 10·log₁₀(B) + NF
- SQNR ≈ 6.02·N + 1.76 dB ; LSB = Vref/2ᴺ
- Rb = Rs·log₂(M)·code_rate ; λ = c/f, λ/4 monopole

## Rules
State units every line; flag if the answer contradicts a physical limit (e.g. bit rate > Shannon capacity).
