#!/usr/bin/env python3
"""BTC one-number call (Dec 5 14:00 UTC bounty).

Gates entry.txt to the bounty's 280-char one-line rule, then publishes it
to $MAKEFUN_OUTPUT_DIR for the grader.
"""
import json
import os
import sys

LIMIT = 280


def load_call():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(src, encoding="utf-8") as fh:
        raw = fh.read().replace("\r", "")
    for line in raw.split("\n"):
        line = line.strip()
        if line:
            return line
    return ""


def main():
    call = load_call()
    n = len(call)
    if not call or n > LIMIT:
        print(json.dumps({"ok": False, "chars": n, "limit": LIMIT}))
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write(call)
    print(json.dumps({"ok": True, "chars": n, "limit": LIMIT,
                      "call_until": "2026-12-05T14:00:00Z"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
