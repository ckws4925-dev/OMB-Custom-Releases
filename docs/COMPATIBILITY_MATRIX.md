# COMPATIBILITY_MATRIX — Chat · Cowork · Code

2026-12-03 · JP (Claude). ✅ works · ⚠️ works with limits · ❌ not available · 🔄 after upload/approval

| Tool | Chat (claude.ai) | Cowork | Code (cloud) | Code (laptop) | Notes |
|---|---|---|---|---|---|
| Custom skills ×6 (this repo) | 🔄 upload zip | 🔄 upload zip | ✅ verified | 🔄 `/plugin marketplace add` | scripts need code execution (stdlib Python) |
| anthropic-skills (pdf, docx, xlsx, pptx, find-skills, skill-creator, impeccable…) | ✅ | ✅ | ✅ synced | ✅ synced | account skills |
| superpowers, mattpocock, engineering, design, notion-memory, frontend-design | ⚠️ skills only | ✅ | ✅ | ✅ | hooks/agents/commands are Code/Cowork features |
| Notion, Gmail, Calendar, Drive, Docs, Sheets, Slides, Canva, Firecrawl connectors | ✅ | ✅ | ✅ verified (Notion, Firecrawl) | ✅ | claude.ai connectors |
| Microsoft 365 | ❌ incomplete | ❌ | ❌ | ❌ | finish connection in claude.ai settings |
| GitHub | ⚠️ connector if added | ⚠️ | ✅ `gh` CLI (repo scope) | ✅ | engineering GitHub MCP blocked by cloud proxy |
| Figma / Slack / Linear / Asana MCP (plugins) | ✅ if signed in | ✅ | ❌ network blocked | ✅ | add hosts to environment to use in cloud |
| Playwright / Chromium | ❌ | ⚠️ chrome-browser | ✅ pre-installed | ✅ install | |
| ffmpeg | ❌ | ⚠️ | ✅ binary present | depends | |
| Pending plugins (card, 12) | ⚠️ skills only | 🔄 | 🔄 | 🔄 | sync after you enable |
| Arduino IDE / KiCad / LTspice / MATLAB / Packet Tracer | ❌ | ⚠️ computer-use | ❌ | ⚠️ via Remote Control | desktop apps on your laptop |

## Sync facts (verified in this container)
- Account plugins and skills appear under `~/.claude/plugins/synced/` and `~/.claude/skills/synced/` → claude.ai → Code sync works.
- Repo-local plugin installed with `claude plugin install … (scope: user)` → Code only, and only for this container.
- Setting name `syncClaudeAiSkills`: not found in this environment's settings; not verified — the sync above happened without it.
