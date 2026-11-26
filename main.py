#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

One status update, at most 120 characters, in the voice of a lost sock.
The line is composed from named parts so the joke's structure is visible
in the code: a status opener, the twist (the sock was never lost, it left),
two domestic grievances, and a punchline that lands in the last words.
"""

import hashlib
import os
import sys


def build_status_update() -> str:
    opener = "Update:"
    twist = "I wasn't lost, I left."
    grievance_foot = "The foot was sweaty,"
    grievance_dryer = "the dryer was loud,"
    punchline = "and the dust bunny listens."
    parts = [opener, twist, grievance_foot, grievance_dryer, punchline]
    return " ".join(parts)


def main() -> int:
    line = build_status_update()
    if not line or line != line.strip():
        print("error: line is empty or has stray whitespace", file=sys.stderr)
        return 1
    if len(line) > 120:
        print(f"error: line is {len(line)} chars, over the 120 limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"line ({len(line)} chars): {line}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
