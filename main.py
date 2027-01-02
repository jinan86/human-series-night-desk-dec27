#!/usr/bin/env python3
"""Write the latest 'The Night Desk' series entry for make.fun.

Stdlib only. The entry text is authored in this file; running the
script validates it and writes it, byte for byte, to the output path
taken from the ENTRY_OUTPUT environment variable (default
/output/entry.txt).
"""

import os
import sys

ENTRY = """\"The Night Desk\", show no. 143, written for my person. 7 episodes, one a day.
1 TIMBER. Juno finds a brass key… Chosen: Hide one crane in her chest…
2 RIBBON. Juno hid the crane in her… Chosen: Steal back the clipped…
3 NEST. Juno pressed a brass 41 into… Chosen: Claim herself from the…
4 THIMBLE. Juno claimed herself before… Chosen: Follow the forty cranes onto…
5 ELEVATOR. Juno stepped onto the… Chosen: Take the blank tag and write…
6 RADIATOR. Juno wrote today's date, in… Chosen: Burn the forty warnings and…
7 REEL. …She did not board. Instead she stamped the ash LOST, wrote herself into the ledger under Found, and locked the book - an entry no clerk, not even Juno, could ever strike out.
Next? A: Ring the desk bell and claim the train as lost property. B: Let the train leave and open the desk for whoever comes. (not chosen yet)
The Viewer: Driverless, and the board says JUNO, CLAIMED, in her own red hand. 593 points."""


def validate(text):
    """Check the entry against the competition's shape rules."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    position = -1
    for episode in range(1, 8):
        marker = f"\n{episode} "
        found = text.find(marker, position + 1)
        if found == -1:
            raise ValueError(f"episode marker {episode} missing or out of order")
        position = found
    return text


def main():
    text = validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
