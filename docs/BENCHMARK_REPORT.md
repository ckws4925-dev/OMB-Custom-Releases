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

---

## v2.1 — skill-preflight (2026-12-04, JP)
Method: 8 prompts (6 work, 2 should-not-trigger), `claude -p --plugin-dir`, max 6 turns, one run each: **old** = v2.0.0 (no preflight) vs **new** = v2.1.0 (skill + UserPromptSubmit hook). Same container; Jem's claude.ai skill uploads were synced in both. Raw: `bench/preflight/`.

| Prompt | Old: skills loaded | New: skills loaded |
|---|---|---|
| battery runtime | power-battery-budget | power-battery-budget |
| BOM ≤ 900 ฿ | bom-cost-check | bom-cost-check |
| ESP32 resets on Wi-Fi | esp32-embedded | esp32-embedded + circuit-design-check |
| LoRa RSSI lab report | engineering-report-th + rf-link-budget | same |
| 125 kHz coil turns | lf-rfid-coil | lf-rfid-coil |
| CSI dashboard plan | brainstorming | brainstorming + esp32-embedded |
| "โอเค ขอบคุณ…" | — | — |
| TCP vs UDP one line | — | — |

| Metric | Old | New |
|---|---|---|
| Work prompts with a fitting skill | 6/6 | 6/6 |
| Skill loaded before other tools | 6/6 | 6/6 |
| No skill on chit-chat / one-line fact | 2/2 | 2/2 |
| Hook context delivered | — | 8/8 |
| Visible `🧭 สกิล:` line before work | 0 | yes (checked in full transcript of a follow-up run; final-answer-only capture missed it) |
| Cost / output tokens (8 runs) | $2.38 / 24.8k | $2.48 / 27.4k (+4% / +10%) |

Reading: with v2 descriptions, routing in Claude Code was already right on these prompts, so the preflight did not change accuracy here. What it adds: a visible one-line choice you can check, process+domain pairing on cross-domain tasks, and a gate for claude.ai Chat/Cowork where there is no hook. Not measured: vague/ambiguous prompts, Chat/Cowork, variance (n=1).
