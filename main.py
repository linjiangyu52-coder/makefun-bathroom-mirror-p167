"""Entry for make.fun: The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short note to /output/entry.txt. The competition gate requires
UTF-8 text of 1 to 140 characters, not only white space, so the note is
checked against those limits before it is written.
"""

import os
import sys

# The note: dry, specific, and warm underneath -- a partner who keeps
# rescuing the keys and keeps believing anyway.
NOTE = (
    "I moved your keys to the bowl by the door for the 40th time. "
    "The bowl believes in you. So do I, against the evidence."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check(note: str) -> None:
    """Fail loudly if the note would not pass the competition gate."""
    if not note.strip():
        raise ValueError("note is empty or only white space")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note is {len(note)} characters, over the {MAX_CHARS} limit")
    if "\n" in note:
        raise ValueError("note must be a single line")
    note.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    check(NOTE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"wrote {len(NOTE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
