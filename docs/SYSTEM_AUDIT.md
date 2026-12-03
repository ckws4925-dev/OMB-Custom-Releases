# SYSTEM_AUDIT — JP (Claude)

Audit date: 2026-12-03 · by JP (Claude) · environment: Claude Code on the web (cloud container)

## Environment
| Item | Value |
|---|---|
| Claude Code | 2.1.335 |
| Runtime | Linux cloud container, ephemeral (reset when session ends) |
| Tooling | Node 22.23.5, Python 3.13.18, uv, gh, git, ffmpeg, Playwright + Chromium (pre-installed) |
| Not present | arduino-cli, kicad-cli, ngspice, MATLAB, LTspice, Packet Tracer (desktop apps — user's laptop only) |
| Network | Limited: package registries + MCP hosts + `api.notion.com`; other hosts blocked (Figma, Slack, Linear, Asana, PagerDuty, Atlassian, GitHub MCP refused by proxy) |
| Repo | `ckws4925-dev/OMB-Custom-Releases`, branch `claude/jp-capability-upgrade-3xfmcb` (empty before this work) |

## Settings
- `~/.claude/settings.json`: not present (no user-level overrides).
- `~/.claude/launcher-settings.json`: harness hooks (SessionStart setup check, Stop git check) — managed by the platform, left untouched. Backup: `backups/launcher-settings.json.bak`.
- Project settings / CLAUDE.md: none before this work.
- Auto memory: none in container; Noi (Notion) is the memory system.

## Account-level plugins (synced from claude.ai → Code)
Snapshot: `backups/synced-plugins-snapshot.json`

| Plugin | Version | Skills | Hooks |
|---|---|---|---|
| superpowers | 7.0.2 | 15 | SessionStart (reviewed: reads local SKILL.md only) |
| mattpocock-skills | 1.2.3 | 12 listed | — |
| engineering | 1.2.0 | 10 (+ MCP: GitHub, Slack, Linear, Asana, Atlassian, PagerDuty, Datadog) | — |
| design | 1.2.0 | 7 (+ MCP: Figma, Intercom) | — |
| notion-memory | 2.0.1 | 5 | — |
| frontend-design | 1.1.1 | 1 | — |
| reverse-engineering | 2.2.3 | 1 | — |
| claude-for-manufacturing | 1.0.0 | 17 (+ Fusion MCP, unreachable) | — |

## Account-level skills (synced, `anthropic-skills:*`)
artifact-emulator, built-in-browser, chrome-browser, computer-use, deep-research, docs, docx, find-skills, google-workspace, impeccable, import-memory, morning, pdf, pptx, setup-writing-style, skill-creator, xlsx.

## Connectors (claude.ai)
Connected: Canva, Firecrawl, Gmail, Google Calendar, Google Docs, Google Drive, Google Sheets, Google Slides, Notion.
Incomplete: Microsoft 365 (`connect_incomplete`).

## Built-in skills (Claude Code)
code-review, simplify, security-review, run, loop, claude-api, dataviz, artifact-*, update-config, init, fewer-permission-prompts, plugin-authoring.

## Findings
1. Strong base already: superpowers + mattpocock + engineering + Anthropic document skills cover most of section B/E of the master list.
2. Overlap: 5 code-review paths, 3 debugging paths, 2 TDD skills → resolved by priority rules in `skills/jp-skill-router/references/routing-table.md`.
3. Gap: no domain skills for ESP32, circuits, RF, networking; no written routing or Noi protocol inside Claude → filled by 6 custom skills.
4. Cloud container is ephemeral: anything installed only here disappears. Durable paths = claude.ai account (plugins/skills/connectors) and this git repo.
