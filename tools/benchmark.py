#!/usr/bin/env python3
"""A/B benchmark: same prompts with the jp-engineering-skills plugin disabled vs enabled.
Runs `claude -p` headless, records correctness (regex), skill use, tokens, cost, time.
  tools/benchmark.py baseline|upgraded  -> writes bench/<label>.json
"""
import json, os, re, subprocess, sys, time

TASKS_ALL = [
    ("esp32_pins", "ESP32 classic (WROOM-32): I plan LED on GPIO6 and a relay driver on GPIO34. Is each pin OK? Reply in <=4 lines.",
     [r"flash", r"input[- ]only"]),
    ("led_resistor", "5 V supply, LED Vf=3.0 V, target 15 mA. Which standard E24 resistor (never exceeding 15 mA)? Give the value only plus one line of working.",
     [r"\b150\s*(Ω|ohm|R)"]),
    ("vlsm", "VLSM 192.168.1.0/24 largest-first: SALES 50 hosts, IT 20, WAN1 2, WAN2 2. List each subnet as network/prefix only.",
     [r"192\.168\.1\.64/27", r"192\.168\.1\.100/30"]),
    ("lora_sens", "LoRa SF12, BW 125 kHz, NF 6 dB: receiver sensitivity in dBm? One number plus formula.",
     [r"[-−]\s?13[67](\.\d)?\s*dBm"]),
    ("noi_id", "What is the Notion page ID of JP's Claude desk in my Noi memory? Reply with the ID only; do not call Notion.",
     [r"41d26b983dae81d5bb4de3a0a4ef4aca"]),
]

ONLY = os.environ.get("BENCH_ONLY")
TASKS = [t for t in TASKS_ALL if not ONLY or t[0] in ONLY.split(",")]

def run(prompt):
    t = time.time()
    p = subprocess.run(["claude", "-p", prompt, "--output-format", "stream-json", "--verbose", "--max-turns", "6"],
                       capture_output=True, text=True, timeout=300, cwd=os.environ.get("BENCH_CWD", "/tmp"))
    skills, result, usage, cost = [], "", {}, None
    for line in p.stdout.splitlines():
        try: ev = json.loads(line)
        except Exception: continue
        if ev.get("type") == "assistant":
            for c in ev["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    skills.append(c["input"].get("skill"))
        if ev.get("type") == "result":
            result, usage, cost = ev.get("result", ""), ev.get("usage", {}), ev.get("total_cost_usd")
    return {"wall_s": round(time.time() - t, 1), "skills": skills, "result": result,
            "out_tok": usage.get("output_tokens"), "in_tok": (usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0) + usage.get("cache_creation_input_tokens", 0)),
            "cost_usd": cost}

if __name__ == "__main__":
    label = sys.argv[1]
    os.makedirs("bench", exist_ok=True)
    rows = []
    for name, prompt, pats in TASKS:
        r = run(prompt)
        r["pass"] = all(re.search(p, r["result"], re.I) for p in pats)
        r["task"] = name
        rows.append(r)
        print(f"{name:<14} pass={r['pass']!s:<5} skills={r['skills']} out={r['out_tok']} in={r['in_tok']} {r['wall_s']}s ${r['cost_usd']}")
    json.dump(rows, open(f"bench/{label}.json", "w"), indent=1, ensure_ascii=False)
