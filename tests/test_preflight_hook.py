"""Tests for the skill-preflight UserPromptSubmit hook."""
import json
import os
import pathlib
import subprocess
import sys

HOOK = pathlib.Path(__file__).resolve().parents[1] / "hooks" / "preflight_reminder.py"


def run(prompt, env_extra=None, raw=None):
    env = dict(os.environ, **(env_extra or {}))
    env.pop("JP_PREFLIGHT", None) if not env_extra else None
    stdin = raw if raw is not None else json.dumps({"prompt": prompt, "hook_event_name": "UserPromptSubmit"})
    p = subprocess.run([sys.executable, str(HOOK)], input=stdin, capture_output=True, text=True, env=env, timeout=10)
    assert p.returncode == 0
    return p.stdout.strip()


def test_work_prompt_gets_reminder():
    out = json.loads(run("แบต 2000mAh ESP32 นอน 15uA ตื่นส่ง LoRa ทุก 10 นาที อยู่ได้กี่วัน"))
    ctx = out["hookSpecificOutput"]["additionalContext"]
    assert out["hookSpecificOutput"]["hookEventName"] == "UserPromptSubmit"
    assert "skill-preflight" in ctx and "Skill tool" in ctx


def test_silent_for_ack_slash_and_short():
    for p in ["ขอบคุณครับ", "ok", "ต่อเลย", "/code-review", "!ls", "hi", ""]:
        assert run(p) == "", p


def test_disable_env_and_bad_input():
    assert run("ช่วยออกแบบวงจร LDO 3.3V ให้หน่อย", {"JP_PREFLIGHT": "off"}) == ""
    assert run(None, raw="not json") == ""
