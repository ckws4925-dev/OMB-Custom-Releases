# Routing table — extended (JP)

Updated: 2026-12-03 by JP (Claude) — v2.0.0. Source of truth for *what is installed* is `SKILL_REGISTRY.md` at repo root.

## Overlap resolution

| Capability | Candidates | Use | Why |
|---|---|---|---|
| Code review | built-in `code-review`, `mattpocock-skills:code-review`, `engineering:code-review`, `pr-review-toolkit`, `code-review` plugin | built-in `code-review` | already loaded, effort levels, no install |
| Debugging | `superpowers:systematic-debugging`, `mattpocock-skills:diagnosing-bugs`, `engineering:debug` | superpowers | most rigorous loop |
| TDD | `superpowers:test-driven-development`, `mattpocock-skills:tdd` | superpowers | same purpose; one is enough |
| Planning | `superpowers:writing-plans`, `engineering:architecture`, `engineering:system-design` | superpowers for code; engineering:system-design for system diagrams |
| Skill authoring | `anthropic-skills:skill-creator`, `superpowers:writing-skills`, `mattpocock-skills:writing-for-agents`, `plugin-dev` | skill-creator | official, has evals |
| Memory | Notion MCP (Noi), `notion-memory` plugin, Claude auto-memory | Noi via `noi-memory-protocol` | single source of truth |
| Web scraping | Firecrawl connector, firecrawl plugin, Playwright | Firecrawl connector | already connected; plugin duplicates it |
| Browser automation | pre-installed Playwright (Code), playwright MCP, `chrome-browser` skill | pre-installed Playwright in Code; chrome-browser in Cowork |
| Power / battery | `power-battery-budget`, `circuit-design-check` ldo | power-battery-budget | duty-cycle + runtime + regulator in one |
| Telecom math | `telecom-calc`, `rf-link-budget` | telecom-calc for single numbers; rf-link-budget for a full link |
| Report writing | `engineering-report-th`, `anthropic-skills:docx`, `notion-memory:notion-knowledge-capture` | engineering-report-th for structure, docx/Notion for output |
| ESP32 | `esp32-embedded` (custom), ESP32-AI-Agent-Skill (community) | custom first | ours has tested pin checker; community adds LVGL/Waveshare refs |
| Humanize text | humanizer plugins | not installed | community, overlap with own writing rules |

## Priority order
1. User custom skills (this repo)
2. Anthropic official (`anthropic-skills:*`, Anthropic-tier plugins)
3. Partner (Vercel, Supabase, Firecrawl, Microsoft, Upstash)
4. Community — only after reading SKILL.md and scripts

## Not routed (need user decision)
Apify, Composio, Desktop Commander, Supabase, Vercel, Figma MCP: need account sign-in or broad privileges — see `SECURITY_REPORT.md`.
