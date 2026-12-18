#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight - round-2 polish entry.

The brief: one short funny line, the text a pillow would send the person
sleeping on it at midnight, landing a laugh in a single shot, finishing
with a period, within 140 characters. The program writes that line to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output).

Round 1 died near the bottom with a jealousy angle, so this round is a
completely fresh angle, not a rewrite: the pillow as a fed-up employee
delivering a formal notice about one concrete grievance, with the
verdict saved for the final words.

Three original candidates drafted in this session:

1. "This is your third written warning: the 2:14 a.m. drool breached my
   left seam again, and HR has been copied. I start on the couch Monday."
   (137 chars) Rejected: the couch ending repeats the round-1 territory,
   and the line spends its budget on setup before the laugh.

2. "For the record, you flipped me 47 times tonight for a cold side that
   died in June. I am transferring to the guest room, effective now."
   (134 chars) Rejected: flipping for the cold side is the most worn
   pillow joke there is, and the guest-room transfer lands soft.

3. "Reminder: you set six alarms, snoozed five, and punched me for the
   sixth. Effective tonight, I identify as a brick."
   (115 chars) Chosen: a counted grievance (six alarms, five snoozes,
   one punch) stated with petty formality, and the whole verdict -
   the pillow reclassifying itself as the least sleepable object in
   the room - saved for the last word. Only a pillow could send it,
   and the closing period gives it the deadpan snap.
"""

import os
from pathlib import Path

ENTRY = (
    "Reminder: you set six alarms, snoozed five, and punched me for "
    "the sixth. Effective tonight, I identify as a brick."
)


def check_gate(line: str) -> None:
    """Mirror the sealed gate: 1-140 characters, one line, ends with a period."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1-140")
    if not line.endswith("."):
        raise ValueError("entry must finish with a period")
    if "\n" in line or line != line.strip():
        raise ValueError("entry must be a single line with no stray whitespace")


def output_dir() -> Path:
    """The grader hands the program /output; local runs may redirect it."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_gate(ENTRY)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {target}: {ENTRY}")


if __name__ == "__main__":
    main()
