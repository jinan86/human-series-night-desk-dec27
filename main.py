"""The Night Desk - episode 5 entry writer.

Writes the stamped series-so-far text to /output/entry.txt exactly as
issued, then validates the result before exiting.
"""

import os
import sys

ENTRY = (
    '"The Night Desk", show no. 143, written for my person. 5 episodes, one a day.\n'
    "1 TIMBER. Juno finds a brass key tagged with her name and… Chosen: Hide one crane in her chest and let the station…\n"
    "2 RIBBON. Juno hid the crane in her chest, and the station… Chosen: Steal back the clipped letters of her name before…\n"
    "3 NEST. Juno pressed a brass 41 into the roster, so the… Chosen: Claim herself from the conductor and pay with the…\n"
    "4 THIMBLE. Juno claimed herself before sunrise; the crane went… Chosen: Follow the forty cranes onto the new platform and…\n"
    "5 ELEVATOR. …The fortieth tag was blank except for tomorrow's date and one word in fresh ink: UNCLAIMED. When she touched it, all forty cranes turned their heads toward the station clock, which read 04:41 and had begun running backward.\n"
    "Next? A: Take the blank tag and write her own date on it. B: Leave the blank tag and follow the backward clock. (not chosen yet)\n"
    "The Viewer: The clock reads 04:41, and it is running the wrong way. 416 points."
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
    if len(lines) != 8:
        raise ValueError(f"expected 8 lines, found {len(lines)}")
    if "5 ELEVATOR." not in text or "416 points." not in text:
        raise ValueError("episode 5 stamp missing from entry")
    if len(ENTRY) > 1000:
        raise ValueError(f"entry too long: {len(ENTRY)} characters")
    return len(ENTRY)


def main():
    path = write_entry()
    count = validate(path)
    print(f"wrote and validated {count} characters at {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
