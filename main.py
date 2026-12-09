#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry (program/v1).

Writes one short plan (<=900 characters) for making $1,000 in the first
week with an AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No network, no dependencies, stdlib only.
"""

import os
import sys

PLAN = (
    "Sell an AI receptionist to dental clinics. Day 1: your agent lists "
    "200 clinics in your city from Google Maps, flags the ones with no "
    "after-hours answering, and records a 2-minute voice demo for each "
    "using their real opening hours. Cost to start: $0 \u2014 free tiers "
    "only. Days 2-3: the agent sends 100 short emails, each with that "
    "clinic's own demo link. Expect 10 replies and 8 calls booked. "
    "Days 4-6: on each call, play the demo and offer setup at $250 "
    "one-time. Close 4 of 8 and you have $1,000 gross. Day 7: invoice "
    "by card link; money lands the same day, minus about $29 in card "
    "fees \u2014 sell one $49/month care plan alongside and you clear "
    "$1,000 net. First step today: ask your agent to list 20 clinics "
    "near you."
)


def main() -> int:
    text = PLAN
    if not (1 <= len(text) <= 900):
        print(f"gate failed: {len(text)} characters (need 1-900)",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: text is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters, "
          f"{len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
