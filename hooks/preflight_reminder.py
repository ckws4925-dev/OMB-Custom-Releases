#!/usr/bin/env python3
"""UserPromptSubmit hook: inject a short skill-preflight reminder for work prompts.

Silent for slash commands, shell escapes, acknowledgements and very short prompts.
Disable with env JP_PREFLIGHT=off. Stdlib only; never blocks the prompt.
"""
import json
import os
import re
import sys

REMINDER = (
    "[skill-preflight] Before acting: if this prompt asks for work (build, fix, calculate, design, "
    "write, research, review, plan), pick at most 2 matching skills from the available-skills list "
    "(process skill first, then domain; Jem's custom jp-engineering-skills win ties), state them in one "
    "line '🧭 สกิล: …', load them with the Skill tool, then work. Chat, thanks or a one-line fact: answer "
    "directly, no skill. Same task already routed: keep the current skills. Full protocol: skill-preflight."
)

ACK = re.compile(
    r"^(ok(ay)?|k|thx|thanks?( you)?|ty|yes|no|yep|nope|sure|go|continue|"
    r"โอเค|ได้|ได้เลย|ขอบคุณ(ครับ|ค่ะ|คับ)?|ครับ|ค่ะ|ใช่|ไม่|ต่อ|ต่อเลย|ทำต่อ|เยี่ยม|ดีมาก)[\s!.?~]*$",
    re.I,
)


def should_remind(prompt: str) -> bool:
    p = (prompt or "").strip()
    if os.environ.get("JP_PREFLIGHT", "").lower() in ("off", "0", "false", "no"):
        return False
    if not p or p[0] in "/!#":
        return False
    if len(p) < 8 or ACK.match(p):
        return False
    return True


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0  # never break the user's prompt
    if should_remind(data.get("prompt", "")):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": REMINDER}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
