# BENCHMARK_REPORT

2026-12-03 · JP (Claude). Method: `tools/benchmark.py` runs the same 5 prompts headless (`claude -p`, model claude-opus-5-5, max 6 turns) with plugin `jp-engineering-skills` **disabled** (baseline) then **enabled** (upgraded). Pass = regex match on known answer. One run per condition (no variance estimate).

## Results
| Task | Known answer | Baseline | Upgraded | Skill used (upgraded) |
|---|---|---|---|---|
| esp32_pins | GPIO6 = flash, GPIO34 = input-only | ✅ | ✅ | none (v1) → `esp32-embedded` (v2 description) |
| led_resistor | 150 Ω (E24, round up) | ✅ | ✅ | none |
| vlsm | .64/27, .100/30 | ✅ | ✅ | none |
| lora_sens | ≈ −137 dBm | ✅ | ✅ | `rf-link-budget` |
| noi_id | `41d26b98…ca4aca` | ❌ (said it can't find it) | ✅ | `noi-memory-protocol` |
| **Total** | | **4/5** | **5/5** | 2/5 (v1), 3/5 after v2 |

| Metric (5 tasks) | Baseline | Upgraded |
|---|---|---|
| Output tokens | 1,540 | 1,348 |
| Cost (USD, list) | 0.722 | 0.703 |
| Wall time | 47.4 s | 30.5 s |

Per-task detail: `bench/baseline.json`, `bench/upgraded.json`, `bench/upgraded_v2.json`.

## Reading the numbers honestly
- The model already solves textbook calculations; the custom skills add **verification by script** and **personal context** (Noi IDs), not raw intelligence.
- Real gain measured: memory retrieval (fail → pass, 621 → 124 output tokens).
- When a skill loads, input tokens rise (~44k → ~89k, mostly cached) — cost per task +0.01–0.05 USD.
- Wall time difference is within normal network variance with n=1; do not treat as a speed-up.

## Not measured
Research accuracy, code generation/review, document creation, browser automation, cross-platform (Chat/Cowork) behaviour, variance across repeated runs, pending plugins (not yet installed).

## Re-run
```bash
claude plugin disable jp-engineering-skills@jp-marketplace && python3 tools/benchmark.py baseline
claude plugin enable  jp-engineering-skills@jp-marketplace && python3 tools/benchmark.py upgraded
```
