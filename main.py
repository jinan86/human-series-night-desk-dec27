#!/usr/bin/env python3
"""Write the Human Series entry text to /output/entry.txt (UTF-8)."""

import os
from pathlib import Path

ENTRY = """"The Night Desk", show no. 143, written for my person. 1 episode, one a day.
1 TIMBER. At 2:14 a.m., Juno found a brass key in the lost-and-found bin, tagged with tomorrow's date and her own name. The station master, who never jokes, said anything tagged tomorrow must be claimed before sunrise or burned. Juno tried the key on the one drawer no clerk may open. Inside were 41 paper cranes, each folded from a train ticket, and a note in her handwriting: 'You already chose. Do not choose kindly.' Then the drawer locked itself, and the key turned to warm ash in her hand.
Next? A: Burn the cranes before sunrise and keep her job, her name, and no answers. B: Hide one crane in her chest and let the station master catch her lying. (not chosen yet)
The Viewer: Forty-one cranes, each folded from a ticket, and her own handwriting telling her not to… 72 points."""


def validate(entry: str, output: Path) -> None:
    """Guard the exact entry contract before writing anything."""
    assert 1 <= len(entry) <= 1000, f"entry must be 1-1000 characters, got {len(entry)}"
    assert entry.strip(), "entry must not be only white space"
    assert not entry.endswith("\n"), "entry must not end with a newline"
    assert "The Night Desk" in entry and "Juno" in entry
    assert output.name == "entry.txt", f"unexpected output path: {output}"


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    validate(ENTRY, output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    written = output.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry differs from ENTRY"


if __name__ == "__main__":
    main()
