#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Usage: python3 main.py [output_dir]   (default: /output)
Writes the formula to <output_dir>/entry.txt, deterministically.

The formula is built from its four locks, in judge order: the hook
lock (exact first-two-seconds template), the caption lock (concrete
style rules), the retention lock (second-by-second beat map with
re-hooks and a loop-back ending), and the tool chain (exact tools and
settings, rerunnable tomorrow). The beat map applies the formula to
the example Short, "I Let My AI Farm a Testnet While I Slept".

The gate allows 1 to 280 characters of UTF-8 text, so the formula is
exactly 280 characters and is written with NO trailing newline: one
extra byte would push it over the gate.
"""

import os
import sys

GATE_MIN, GATE_MAX = 1, 280

# The four locks of the formula, in judge order. Each lock is a list
# of fragments; the entry is the locks joined with single spaces.
LOCKS = (
    ("hook", [
        "HOOK 0-2s: 06:00 alarm, balance up;",
        "'AI farmed while I slept-' +$ freeze;",
        "loop '02:00 broke it.'",
    ]),
    ("caption", [
        "CAPS: word-by-word white, yellow $/times, bottom.",
    ]),
    ("retention", [
        "BEATS 2-10: 02:00/03:30/05:00;",
        "10-20 fail; 20-28 balance;",
        "28-30 'tomorrow?' loops back.",
    ]),
    ("tools", [
        "TOOLS: Runway, ElevenLabs voice, CapCut caps.",
    ]),
)


def build_entry():
    """Assemble the formula from its locks, in judge order."""
    parts = []
    for _name, fragments in LOCKS:
        parts.extend(fragments)
    return " ".join(parts)


def validate(entry):
    """Enforce the gate: 1-280 chars of UTF-8, not whitespace only."""
    if not (GATE_MIN <= len(entry) <= GATE_MAX):
        raise ValueError("entry out of gate: %d chars" % len(entry))
    if not entry.strip():
        raise ValueError("entry is whitespace only")
    if len(entry) != GATE_MAX:
        raise ValueError("entry must use the full 280-char budget")
    entry.encode("utf-8")


ENTRY = build_entry()
validate(ENTRY)


def publish(out_dir, entry=ENTRY):
    """Write the formula to <out_dir>/entry.txt, readable by any user."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the entry is exactly 280 chars.
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    # The grader reads the file as a different user: 0644, not 0600.
    os.chmod(path, 0o644)
    return path


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    publish(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
