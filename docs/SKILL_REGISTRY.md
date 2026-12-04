# SKILL_REGISTRY — JP

Updated 2026-12-03 by JP (Claude). Re-check with `python3 tools/skill_registry.py check`.

Legend — Status: ✅ installed · 🟡 pending user approval (install card shown) · ⏭ skipped (duplicate/covered) · ❓ not found / not verified · 🔐 needs account/paid/privileged approval · ⛔ failed security review
Source tier: A = Anthropic · P = partner · C = community · U = user custom

## Custom skills (this repo, plugin `jp-engineering-skills` v2.1.0)
| Skill | Purpose | Scripts | Tests | Status |
|---|---|---|---|---|
| skill-preflight | gate: pick + load ≤2 skills before work; hook in Code | hooks/preflight_reminder.py | 3 | 🆕 v2.1 · zip ready |
| jp-skill-router | domain → skill/tool table (used by preflight) | — | — | ✅ Code (verified load) · zip ready for claude.ai |
| noi-memory-protocol | read/write rules + page IDs for Noi | — | benchmark noi_id ✅ | ✅ Code · zip ready |
| esp32-embedded | ESP32/S3 pin hazards, power, build, test plan | esp32_pin_check.py | 5 | ✅ Code · zip ready |
| circuit-design-check | LED/divider/RC/wire/LDO + schematic checklist | circuit_calc.py | 5 | ✅ Code · zip ready |
| rf-link-budget | FSPL, budget, LoRa sensitivity, range, Fresnel | link_budget.py | 4 | ✅ Code · zip ready |
| network-lab | VLSM + Cisco IOS templates + verification | subnet_calc.py | 4 | ✅ Code · zip ready |
| power-battery-budget | duty-cycle current, runtime, charge, regulator | power_budget.py | 3 | 🆕 v2 · zip ready |
| lf-rfid-coil | LF coil L/turns, resonant C, Q | lf_coil.py | 4 | 🆕 v2 · zip ready |
| bom-cost-check | BOM totals, problems, budget | bom_check.py | 2 | 🆕 v2 · zip ready |
| telecom-calc | dBm, Shannon, noise, ADC, bitrate, λ | telecom.py | 3 | 🆕 v2 · zip ready |
| engineering-report-th | Thai report structure + checklist | — | — | 🆕 v2 · zip ready |
| handwriting-font-pipeline | PDF → glyphs → TTF, Thai marks | — | — | 🆕 v2 · zip ready |

v2 plugin candidates (34 items, catalog search 2026-12-03): see `PLUGIN_SHORTLIST_V2.md`.

## Master list (60)
| # | Item | Type | Tier | Status | Resolution |
|---|---|---|---|---|---|
| 1 | Find Skills | skill | A | ✅ | `anthropic-skills:find-skills` |
| 2 | Skill Creator | skill | A | ✅ | `anthropic-skills:skill-creator` (plugin copy in card is redundant — skip it) |
| 3 | Claude Code Setup | plugin | A | 🟡 | card |
| 4 | Superpowers | plugin | C (obra) | ✅ | v7.0.2 |
| 5 | Grill Me | skill | C | ✅ | `mattpocock-skills:grilling` |
| 6 | Grill with Docs | skill | C | ⏭ | covered by grilling + domain-modeling |
| 7 | Claude Mem | plugin | C | ⏭ | duplicates Noi single source of truth |
| 8 | Caveman | skill | C | ❓ | not in catalog; terse-output style conflicts with accuracy-first rule |
| 9 | Hookify | plugin | A | 🟡 | card (adds hooks) |
| 10 | Plugin Dev | plugin | A | 🟡 | card |
| 11 | Matt Pocock Skills | plugin | C | ✅ | v1.2.3 |
| 12 | Addy Osmani Agent Skills | skills | C | ❓ | not in catalog; GitHub source not reviewed yet |
| 13 | Feature Dev | plugin | A | 🟡 | card |
| 14 | Code Review | skill | A | ✅ | built-in `/code-review` (+ engineering, mattpocock) |
| 15 | Code Simplifier | plugin | A | 🟡 | card (built-in `/simplify` already similar) |
| 16 | PR Review Toolkit | plugin | A | 🟡 | card |
| 17 | Security Guidance | plugin | A | 🟡 | card (hooks; built-in `/security-review` exists) |
| 18 | Triage | skill | C | ⏭ | covered by `engineering:incident-response` + systematic-debugging |
| 19 | Codebase Design | skill | C | ✅ | `mattpocock-skills:codebase-design` |
| 20 | Prototype | skill | C | ✅ | `mattpocock-skills:prototype` |
| 21 | Last30days | skill | C | ⏭ | user decision 2026-12-03: skip paid tools |
| 22 | Firecrawl | connector | P | ✅ | connector connected (plugin = duplicate) |
| 23 | Apify | MCP | P | ⏭ | user decision 2026-12-03: skip paid tools |
| 24 | Context7 | MCP plugin | P | 🟡 | card; needs Context7 sign-in |
| 25 | Scientific Agent Skills | skills | C | ❓ | not in catalog; Firecrawl research tools cover paper search |
| 26 | Agent Browser | CLI | C | ⏭ | Playwright pre-installed in Code; `chrome-browser` skill for Cowork |
| 27 | Playwright MCP | MCP plugin | P | 🟡 | card |
| 28 | Arena Skill | ? | — | ❓ | source not identified |
| 29 | Graphify | ? | C | ❓ | not in catalog |
| 30 | Domain Modeling | skill | C | ✅ | `mattpocock-skills:domain-modeling` |
| 31 | Frontend Design | plugin | A | ✅ | v1.1.1 |
| 32 | Taste Skill | skill | C | ❓ | not in catalog |
| 33 | Impeccable | skill | — | ✅ | `anthropic-skills:impeccable` |
| 34 | Emil Kowalski Skill | skill | C | ❓ | not in catalog |
| 35 | Design Mobile Apps | skill | C | ❓ | not in catalog; `design` plugin partly covers |
| 36 | Craft Anything | skill | C | ❓ | not in catalog |
| 37 | HyperFrames | skill | C | ❓ | not in catalog |
| 38 | FFmpeg Skill | skill | C | ❓ | not in catalog; `ffmpeg` binary present in Code container |
| 39 | Web Design Guidelines | skill | P | ⏭ | covered by impeccable + `design:accessibility-review` |
| 40 | Humanizer | skill | C | 🟡 | card (contained `blader` version) |
| 41–44 | PDF / DOCX / XLSX / PPTX | skills | A | ✅ | `anthropic-skills:*` |
| 45 | Notion | connector | P | ✅ | connected |
| 46 | Google Drive | connector | A | ✅ | connected |
| 47 | Gmail | connector | A | ✅ | connected |
| 48 | Google Calendar | connector | A | ✅ | connected |
| 49 | Obsidian Skills | plugin | C | 🟡 | card; works on laptop only |
| 50 | MCP Builder | skill | A | ⏭ | covered by `plugin-dev:mcp-integration` (card) |
| 51 | GitHub MCP | MCP | P | ✅ partial | `gh` CLI works; engineering GitHub MCP blocked by cloud network |
| 52 | Supabase MCP | plugin | P | 🟡 | card; free tier, sign-in needed |
| 53 | Vercel MCP | plugin | P | 🟡 | card; Hobby free, sign-in needed |
| 54 | Figma MCP | MCP | P | ✅ partial | in `design` plugin; blocked by cloud network, works in Chat/desktop |
| 55 | Desktop Commander | MCP | P | 🟡 | card; high privilege, keep permission prompts on |
| 56 | Composio | MCP | C | ⛔ | broad OAuth aggregator to 3rd-party servers; data-exfiltration surface vs least privilege |
| 57 | Agent SDK Dev | plugin | A | 🟡 | card |
| 58 | Commit Commands | plugin | A | 🟡 | card |
| 59 | Webapp Testing | skill | A | ⏭ | covered by Playwright + built-in `run` |
| 60 | Skill Seekers | tool | C | ❓ | not in catalog |

## Counts (60 items; #41–44 counted as 4)
| Status | Count |
|---|---|
| ✅ Already installed | 22 |
| ✅ Newly installed (custom, Code) | 6 custom skills (not in the 60) |
| 🟡 Pending your approval (card) | 16 |
| ⏭ Skipped — duplicate/covered/paid | 9 |
| ❓ Not found / not verified | 12 |
| 🔐 Needs account / paid / privileged approval | 0 |
| ⛔ Failed security review | 1 |
