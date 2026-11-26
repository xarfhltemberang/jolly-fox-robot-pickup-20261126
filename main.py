"""The Robot Pickup Line Championship entry.

Writes one pickup line, spoken by a robot, to /output/entry.txt.

The joke grows out of being a machine -- autocomplete, a thing a robot
actually does -- rather than a human line with a beep pasted on. The
turn is that the robot did not program the crush in: the machine learned
it on its own, which is charming, a little vulnerable, and repeatable
the same day. The em dash is the beat before the punchline; the line
is written with no trailing newline so the gate sees exactly 85 chars.
"""

import os

ENTRY = "My autocomplete keeps finishing my sentences with your name \u2014 I never taught it that."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
