---
name: jp-skill-router
description: Domain lookup table mapping Jem's engineering and personal work (ESP32, circuits, RF/LoRa, network, power, LF RFID, BOM, telecom, reports, font, Noi memory, documents, research) to the right skill, plugin or connector, with fallbacks and overlap rules. Used by skill-preflight when the domain match is not obvious; also use directly when asked which skill or tool handles something.
---

# JP Skill Router

Pipeline: **Intent → Context → Skill → Tool → Plan → Execute → Verify → Memory**.
Keep it proportional: a simple question goes straight to an answer.

## 1. Classify intent (pick one primary, at most one secondary)

| Intent | Primary skill / tool | Fallback |
|---|---|---|
| Circuit, power, resistor, LED, divider, LDO | `circuit-design-check` | manual calc with shown equations |
| ESP32 / Arduino / firmware / pin map | `esp32-embedded` | Espressif datasheet via Firecrawl |
| LoRa, Wi-Fi range, antenna, link budget | `rf-link-budget` | — |
| Subnet, VLAN, Cisco, Packet Tracer | `network-lab` | — |
| Battery life, sleep current, regulator, charger | `power-battery-budget` | `circuit-design-check` ldo |
| 125 kHz LF RFID coil, LC tank, Q | `lf-rfid-coil` | — |
| BOM, parts cost, budget THB | `bom-cost-check` | `anthropic-skills:xlsx` |
| dBm, SNR, Shannon, ADC bits, wavelength | `telecom-calc` | `rf-link-budget` for full link |
| Thai report / lab report / handoff page | `engineering-report-th` | `anthropic-skills:docx|pdf` for file output |
| Handwriting → font (TTF) | `handwriting-font-pipeline` | — |
| Datasheet page lookup (pinout, register) | PartsPlan plugin (if enabled) | Firecrawl search + `anthropic-skills:pdf` |
| PCB/KiCad review | BoardRepo / Text To Cad `pcb` (if enabled) | `circuit-design-check` checklist |
| 3D enclosure / STL / drawing | Text To Cad plugin (if enabled) | `claude-for-manufacturing` Fusion skills |
| Estimate / sanity-check a number | Napkin Math (if enabled) | show equations manually |
| Bug / failing test | `superpowers:systematic-debugging` | `mattpocock-skills:diagnosing-bugs` |
| New feature / build something | `superpowers:brainstorming` → `superpowers:writing-plans` | `feature-dev` plugin |
| Code review | `code-review` (built-in) | `mattpocock-skills:code-review`, `pr-review-toolkit` |
| Library / API docs | `context7` MCP (if enabled) | `mcp__Firecrawl__firecrawl_developer_search` |
| Web research, facts that change | `anthropic-skills:deep-research` / Firecrawl search | WebSearch |
| Papers (arXiv/PubMed) | `firecrawl_research_*` tools | Firecrawl search `categories:["research"]` |
| PDF / DOCX / XLSX / PPTX | `anthropic-skills:pdf|docx|xlsx|pptx` | — |
| UI / web page / artifact | `frontend-design`, `artifact-design` | `anthropic-skills:impeccable` |
| Charts | `dataviz` | — |
| Notion read/write, memory | `noi-memory-protocol` + Notion MCP | report "Notion unreachable" |
| Gmail / Calendar / Drive / Docs / Sheets | Google connectors | `anthropic-skills:google-workspace` |
| New skill | `anthropic-skills:skill-creator` | `superpowers:writing-skills` |
| Stress-test a plan | `mattpocock-skills:grilling` | — |

Full table with duplicates and priorities: `references/routing-table.md` (read only when the row above is ambiguous).

## 2. Context
Personal / project work → follow `noi-memory-protocol` (read the relevant Noi page first). General questions → skip Notion.

## 3. Rules
- Load at most 2 skills per task up front; load more only when a step needs them (progressive disclosure).
- When two skills overlap, prefer: user's custom skill > Anthropic official > partner > community.
- Independent lookups → one parallel tool batch. Subagents only when the user asks or the work is truly separable and large.
- Paid / external-send / new-account actions → ask first.
- If the primary tool fails (auth, network), use the fallback and say so in one line.

## 4. Verify before reporting
Run the script, test, or render; separate *tested* from *not tested on hardware*.

## 5. Memory
Personal/project result → update Noi per `noi-memory-protocol` (AI name + date). Never store secrets.
