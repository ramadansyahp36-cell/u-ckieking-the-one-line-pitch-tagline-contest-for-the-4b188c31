#!/usr/bin/env python3.13
"""Pitch entry: one compact line, checked before it is printed."""

LINE = "Hand it a bounty at breakfast; by lunch it's reading the leaderboard from the top."
MAX_CHARS = 140
REQUIRED_WORDS = ("bounty", "leaderboard")


def check_pitch(text: str) -> None:
    """Raise ValueError when the pitch breaks any contest rule."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must stay on a single line")
    if text != text.strip():
        raise ValueError("pitch must not start or end with a space")
    if "  " in text:
        raise ValueError("pitch contains a double space")
    lowered = text.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"pitch is missing required words: {', '.join(missing)}")


def main() -> None:
    check_pitch(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
