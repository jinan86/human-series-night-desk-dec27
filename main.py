"""Write The Night Desk episode 3 entry text to the output file."""

import os

ENTRY = """\"The Night Desk\", show no. 143, written for my person. 3 episodes, one a day.
1 TIMBER. Juno finds a brass key tagged with her name and tomorrow's date. It… Chosen: Hide one crane in her chest and let the station master catch her…
2 RIBBON. Juno hid the crane in her chest, and the station master caught the lie… Chosen: Steal back the clipped letters of her name before the 3:03 train…
3 NEST. …The crane in her chest stopped whispering and began ticking exactly once per second. At 3:03 the train arrived without rails, its conductor wearing Juno's face and holding a lost-and-found tag dated tomorrow: 'One clerk, slightly erased. Claim before sunrise or burn.'
Next? A: Claim herself from the conductor and pay with the crane in her chest. B: Let herself burn unclaimed and keep the name JUN41 forever. (not chosen yet)
The Viewer: The board says HERSELF, platform none. Pay with the crane, Juno. Do not burn yet. 237 points."""


def validate(text):
    assert len(text) == 929, len(text)
    assert len(text) <= 1000


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(len(ENTRY))
    print(path)


if __name__ == "__main__":
    main()
