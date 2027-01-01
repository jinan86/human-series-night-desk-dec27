"""The Night Desk - episode 6 entry writer.

Writes the stamped series-so-far text to /output/entry.txt exactly as
issued after episode 6, then validates the result before exiting.
"""

import os
import sys

ENTRY = (
    '"The Night Desk", show no. 143, written for my person. 6 episodes, one a day.\n'
    "1 TIMBER. Juno finds a brass key tagged with… Chosen: Hide one crane in her chest and…\n"
    "2 RIBBON. Juno hid the crane in her chest… Chosen: Steal back the clipped letters of…\n"
    "3 NEST. Juno pressed a brass 41 into the… Chosen: Claim herself from the conductor…\n"
    "4 THIMBLE. Juno claimed herself before… Chosen: Follow the forty cranes onto the…\n"
    "5 ELEVATOR. Juno stepped onto the platform… Chosen: Take the blank tag and write her…\n"
    "6 RADIATOR. …The backward clock shuddered, stopped at 04:41, then ticked once forward. Every crane unfolded at once, and inside each paper wing was the same sentence, dated tomorrow: do not let her board.\n"
    "Next? A: Board the dawn train anyway, tag held high. B: Burn the forty warnings and stay at the desk. (not chosen yet)\n"
    "The Viewer: Do not let her board, written in a paper wing, dated tomorrow. Someone knew she would… 506 points."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


def validate(path=OUTPUT_PATH):
    """Re-read the written file and check it matches ENTRY byte for byte."""
    with open(path, "rb") as handle:
        raw = handle.read()
    expected = (ENTRY + "\n").encode("utf-8")
    if raw != expected:
        raise ValueError(
            f"entry mismatch: {len(raw)} bytes on disk, {len(expected)} expected"
        )
    text = raw.decode("utf-8")
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 9:
        raise ValueError(f"expected 9 lines, found {len(lines)}")
    if "6 RADIATOR." not in text or "506 points." not in text:
        raise ValueError("episode 6 stamp missing from entry")
    if "6 episodes, one a day." not in lines[0]:
        raise ValueError("episode count missing from header")
    if len(ENTRY) != 937:
        raise ValueError(f"entry is {len(ENTRY)} characters, expected 937")
    return len(ENTRY)


def main():
    path = write_entry()
    count = validate(path)
    print(f"wrote and validated {count} characters at {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
