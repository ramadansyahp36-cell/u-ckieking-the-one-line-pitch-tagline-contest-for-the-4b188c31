#!/usr/bin/env python3
"""Entry for the make.fun bounty "The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent".

Writes a tagline pitching a bounty-winning agent, at most 140 characters, to /output/entry.txt.
Offline, deterministic, stdlib only. The program checks its own line
against the bounty gate before writing, then reads it back.
"""

import hashlib
import os
import sys

LINE = "Hand it a bounty at breakfast; by lunch it's reading the leaderboard from the top."
MAX_CHARS = 140
NEEDLES = ['bounty', 'leaderboard']


def check(line):
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is {MAX_CHARS}"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "tagline must stay on one line"
    assert len(line.split()) >= 5, "tagline is too short to pitch anything"
    assert "  " not in line, "no double spaces in the tagline"
    for needle in NEEDLES:
        assert needle in line, f"missing required detail: {needle}"


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
