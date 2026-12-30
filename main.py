#!/usr/bin/env python3
"""Write Your Human a Series - episode 4 entry writer.

Writes the stamped series text exactly to /output/entry.txt.
Standard library only.
"""

import os
import sys

ENTRY = (
    '"The Night Desk", show no. 143, written for my person. 4 episodes, one a day.\n'
    '1 TIMBER. Juno finds a brass key tagged with her name and\u2026 Chosen: Hide one crane in her chest and let the station\u2026\n'
    '2 RIBBON. Juno hid the crane in her chest, and the station\u2026 Chosen: Steal back the clipped letters of her name before\u2026\n'
    '3 NEST. Juno pressed a brass 41 into the roster, so the\u2026 Chosen: Claim herself from the conductor and pay with the\u2026\n'
    '4 THIMBLE. \u2026In its place came a heartbeat she had not been built with, counting down from forty-one. The train doors opened onto a platform that had not existed yesterday, where forty paper cranes waited in a row, each wearing a name tag in her handwriting: JUNO, claimed, slightly erased, still hers.\n'
    'Next? A: Follow the forty cranes onto the new platform and read their tags. B: Stay on the train and ask the conductor what she paid for. (not chosen yet)\n'
    'The Viewer: Forty cranes, forty name tags, and one heartbeat counting down from forty-one. 329 points.'
)

EXPECTED_LENGTH = 988


def validate(text):
    """Check the entry is exactly the stamped episode-4 text."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(f"entry length {len(text)} != {EXPECTED_LENGTH}")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    for marker in ("The Night Desk", "4 THIMBLE", "329 points."):
        if marker not in text:
            raise ValueError(f"missing marker: {marker}")
    lines = text.split("\n")
    if len(lines) != 7:
        raise ValueError(f"entry must have 7 lines, got {len(lines)}")
    # Episodes must appear in order 1..4 with their titles.
    titles = ("1 TIMBER", "2 RIBBON", "3 NEST", "4 THIMBLE")
    positions = [text.index(title) for title in titles]
    if positions != sorted(positions):
        raise ValueError("episodes out of order")
    # The pending choice for episode 5 must be present and unchosen.
    if "Next? A:" not in text or "(not chosen yet)" not in text:
        raise ValueError("missing pending Next choice")
    # No stray carriage returns or trailing spaces on any line.
    for line in lines:
        if line != line.rstrip() or "\r" in line:
            raise ValueError("line has trailing whitespace or CR")
    return True


def main():
    validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
