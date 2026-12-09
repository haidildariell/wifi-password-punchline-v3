#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint v3 entry.

Writes one single-line joke about a Wi-Fi password to entry.txt.
Stdlib only, deterministic, no network, no side effects beyond the output file.
"""

import os
import sys

# The entry, built from named beats so each part earns its place:
# setup names the password, turn breaks the rule, close lands the image.
SETUP = 'The museum Wi-Fi password is "donottouch"'
TURN = "the guard read it, tapped the painting"
CLOSE = "and the alarm sprayed glitter."

MAX_CHARS = 140


def build_entry() -> str:
    """Assemble the single-line joke from its three beats."""
    return f"{SETUP} \u2014 {TURN}, {CLOSE}"


def validate(text: str) -> str | None:
    """Return an error message if the text fails the gate, else None."""
    if not text or not text.strip():
        return "entry is empty or whitespace only"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS} gate"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main() -> int:
    text = build_entry()
    error = validate(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
