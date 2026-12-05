"""make.fun bounty entry: The Excuse You Blurt Out After Wiping Production.

A tiny deterministic program (standard library only, no network, no
randomness) that writes a single original one-liner to /output/entry.txt.

The line is one blurted excuse in three beats, the way a developer
actually sounds in the first second after the production database is gone:
  * RELIEF      -- "Relax" plus the safety net: the replica has everything
  * COLLAPSE    -- the safety net was worthless; the replica is a fossil
                   that stopped syncing three weeks ago
  * CALLBACK    -- out of arguments, he repeats the word he started with,
                   so the joke closes on itself
Real dev texture (replica, syncing), a real first-second voice, and the
funny part lands inside the line itself.
"""

import os

RELIEF = "Relax"
SAFETY_NET = "the replica has everything"
COLLAPSE = "It stopped syncing three weeks ago"
CALLBACK = "but relax"

# Em dash (U+2014) joins the reassurance to the safety net, exactly as spoken.
LINE = RELIEF + " \u2014 " + SAFETY_NET + ". " + COLLAPSE + ", " + CALLBACK + "."

OUTPUT_PATH = "/output/entry.txt"
MAX_LEN = 140  # competition gate: 1-140 characters, single line


def main() -> None:
    # Enforce the competition gate before writing: 1-140 chars, one line.
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-{MAX_LEN}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be exactly one non-empty line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
