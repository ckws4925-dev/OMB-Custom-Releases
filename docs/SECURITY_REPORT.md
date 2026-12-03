# SECURITY_REPORT

2026-12-03 · JP (Claude). Principle: least privilege, no disabled permission checks, approval before new accounts/paid APIs/external data sends.

## Reviewed and passed
| Item | What was checked | Result |
|---|---|---|
| 6 custom skills | full source written here; stdlib only; no network, no subprocess, no file writes; secret regex scan | pass |
| superpowers SessionStart hook | `hooks.json`, `session-start` script | reads local SKILL.md and prints it; no network | pass |
| Existing synced plugins | grep for curl/wget/eval/base64 in hooks/scripts | only maintainer scripts (version bump/packaging), not auto-run | pass |
| Anthropic-tier plugins in card | publisher tier `anthropic`, directory review, upstream `anthropics/claude-plugins-official` | pass — hooks noted below |
| Partner plugins (context7, playwright) | tier `partner`, directory review | pass — remote MCP, needs sign-in (context7) |

### Privilege notes for the card
- **Security Guidance, Hookify**: add hooks (run on edits/prompts/Stop). Anthropic-published; reach `privileged`. Fine, but they add latency per turn.
- **pr-review-toolkit, commit-commands, plugin-dev**: reach `privileged` (can run git/shell through Claude's normal permission prompts).
- **context7**: sends library names/queries to `mcp.context7.com`. Do not paste private code into queries.

## Needs your approval (not installed)
| Item | Risk / reason |
|---|---|
| Apify, Last30days | paid/API-key services; queries leave Anthropic |
| Supabase, Vercel | account OAuth with write access to cloud projects |
| Desktop Commander | unrestricted shell + filesystem on your laptop |
| Obsidian plugin | local vault access (laptop only) |
| Humanizer | community; choose the `contained` (no hooks) version if wanted |

## Failed review
| Item | Reason |
|---|---|
| Composio | single OAuth hub that brokers tokens to many third-party apps; wide blast radius, overlaps existing connectors |

## Not reviewed
12 community items not in the catalog (see registry ❓). Before installing any: read SKILL.md + scripts, check license, pin a commit hash, record it in `SKILL_REGISTRY.md`.

## Data handling
- Noi: no passwords/API keys/tokens written (enforced in `noi-memory-protocol`).
- Benchmark prompts contained no personal data except a Notion page ID (already in your workspace).
