#!/usr/bin/env python3
"""Write the episode 2 Human Series entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """"The Night Desk", show no. 143, written for my person. 2 episodes, one a day.
1 TIMBER. Juno finds a brass key tagged with her name and tomorrow's date. It… Chosen: Hide one crane in her chest and let the station master catch her…
2 RIBBON. …The station master weighed the ash, counted aloud to forty, and asked where the forty-first was. 'Burned,' Juno said, and the crane unfolded against her heart, its ticket stamped 3:03 a.m. tomorrow, seat 41, passenger: Juno. He caught the lie by her ringing ribs. Then he took a brass punch and clipped her name off the roster, one letter at a time, until the board read only JUN. 'Now,' he said, 'who folded them?' The crane whispered in her voice: 'You did, on the nights you begged us to erase.'
Next? A: Steal back the clipped letters of her name before the 3:03 train arrives. B: Board that train as JUN and meet the self who folded the cranes. (not chosen yet)
The Viewer: Clipped one letter at a time, until the board read only JUN. 141 points."""


def validate(entry: str, output: Path) -> None:
    """Check the entry contract before anything is written."""
    assert 1 <= len(entry) <= 1000, f"entry must be 1-1000 characters, got {len(entry)}"
    assert entry.strip(), "entry must not be only white space"
    assert not entry.endswith("\n"), "entry must not end with a newline"
    assert "1 TIMBER." in entry, "episode 1 stamp missing"
    assert "2 RIBBON." in entry, "episode 2 stamp missing"
    assert entry.index("1 TIMBER.") < entry.index("2 RIBBON."), "episodes out of order"
    assert "141 points." in entry, "Viewer points line missing"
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
