# JP Engineering Skills

Custom Agent Skills for JP (Claude) — packaged as a Claude Code plugin and as zip files for claude.ai.

| Skill | What it does |
|---|---|
| `skill-preflight` | Gate before any task: pick ≤2 skills (process → domain), announce `🧭 สกิล: …`, load, then work. Claude Code: + UserPromptSubmit hook (`hooks/`), off with `JP_PREFLIGHT=off` |
| `jp-skill-router` | Domain lookup table (skill/plugin/connector per domain) used by skill-preflight |
| `noi-memory-protocol` | How to read/write the shared Notion memory "Noi" safely (no secrets, AI name + date) |
| `esp32-embedded` | ESP32/ESP32-S3 pin-hazard checker, power budget, build and bench-test workflow |
| `circuit-design-check` | LED/divider/RC/wire-drop/LDO calculators + schematic/PCB review checklist |
| `rf-link-budget` | FSPL, link margin, LoRa sensitivity, max range, Fresnel zone |
| `network-lab` | VLSM planner + Cisco IOS templates for Packet Tracer labs |
| `power-battery-budget` | Duty-cycle average current, battery runtime, charge time, LDO vs buck |
| `lf-rfid-coil` | 125 kHz coil inductance, turns, resonant C, Q/bandwidth |
| `bom-cost-check` | BOM CSV totals (THB), missing price/source, duplicates, budget |
| `telecom-calc` | dBm/mW, Shannon, noise floor, ADC SQNR, bit rate, wavelength |
| `engineering-report-th` | Thai report/handoff structure: equations+units, tested vs not tested |
| `handwriting-font-pipeline` | Handwriting template PDF → vector glyphs → TTF with Thai marks |

Install (Claude Code):
```bash
claude plugin marketplace add ckws4925-dev/OMB-Custom-Releases
claude plugin install jp-engineering-skills@jp-marketplace
```
claude.ai / Cowork: upload `dist/<skill>.zip` in Settings → Skills.

Scripts use the Python standard library only. Tests: `python3 -m pytest tests -q`.
Plugin shortlist (v2): `docs/PLUGIN_SHORTLIST_V2.md`. Reports: `docs/` (audit, registry, install, compatibility, security, benchmark, memory, user guide).
