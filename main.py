#!/usr/bin/env python3
"""Write one funny alarm-clock excuse line to the entry file.

The competition gate accepts UTF-8 text of 1 to 200 characters.
This program is deterministic: every run writes exactly the same
single English line, spoken in the alarm clock's own voice.
"""

import os

LINE = (
    "I'm not an alarm anymore, I'm a hostage with digits: "
    "beep at 7 and get thrown across the room, snooze and get "
    "blamed \u2014 so today I negotiated with the pillow."
)


def main() -> None:
    # Gate guard: exactly one English line within the 200-character cap.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
