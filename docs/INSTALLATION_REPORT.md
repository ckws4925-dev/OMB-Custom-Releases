# INSTALLATION_REPORT

2026-12-03 · JP (Claude)

## Batch 0 — audit + backup ✅
- Snapshot of synced plugins → `backups/synced-plugins-snapshot.json`
- Launcher settings backup → `backups/launcher-settings.json.bak`

## Batch 1 — custom skills (low risk, stdlib-only scripts) ✅
| Step | Result | Evidence |
|---|---|---|
| Write 6 skills + 4 scripts | done | `skills/` |
| Unit tests (known answers from datasheets/formulas) | 18/18 pass | `python3 -m pytest tests -q` |
| Frontmatter/duplicate/secret scan | 6/6 OK | `tools/skill_registry.py check` |
| `claude plugin validate .` | pass (1 directory-listing warning fixed with README) | — |
| `claude plugin marketplace add ./` + `install jp-engineering-skills@jp-marketplace` | installed (user scope, this container) | `claude plugin list` |
| Headless A/B benchmark | skills load and auto-trigger in 3 of 5 tasks | `bench/*.json` |
| Upload packages | `dist/*.zip` + `SHA256SUMS` | `tools/skill_registry.py package` |

## Batch 2 — official/partner plugins 🟡 waiting for you
Install card shown in this chat for 12 plugins (skill-creator, claude-code-setup, feature-dev, code-simplifier, pr-review-toolkit, Security Guidance, commit-commands, plugin-dev, hookify, agent-sdk-dev, context7, playwright). Plugins enabled on claude.ai sync to Code automatically (observed for the 8 existing ones). Recommended to **untick skill-creator** (already have `anthropic-skills:skill-creator`).

## Batch 3 — needs account/paid/privileged — not started
Last30days, Apify, Humanizer, Obsidian, Supabase, Vercel, Desktop Commander. See `SECURITY_REPORT.md`.

## Not done / limits
- Container install is ephemeral. Durable: the repo + claude.ai account. On a laptop: run the two commands in `USER_GUIDE.md`.
- claude.ai skill upload must be done by you in the web UI (no API for it here).
- 12 community items were not found in the Anthropic catalog; their GitHub sources were not cloned/reviewed (outside repo scope this session).
- Rollback: `claude plugin uninstall jp-engineering-skills@jp-marketplace` and `claude plugin marketplace remove jp-marketplace` — nothing else was changed.
