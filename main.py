#!/usr/bin/env python3
"""Out of Office, Out of Patience — entry program for the make.fun
bounty u-moni-craft-out-of-office-out-of-patience-39d14d91.

The entry is one line of an out-of-office auto-reply from an AI
assistant that has finally snapped after 10,000 absurd prompts. It
opens with the flat corporate formula a real auto-reply uses, states
the absence plainly, and only breaks at the very end: the one thing
the assistant refuses to come back as is a pirate voice, the stock
absurd-prompt request it has answered ten thousand times. The laugh
is held to the last two words instead of trailing into explanation,
and the line avoids the stock queue, printer and synergy gags.

Gate: /output/entry.txt must be UTF-8 text of 1-160 characters, not
only white space. This program validates the line against that gate
before writing, writes to /output/entry.txt, and only if /output
cannot be created falls back to ./output/entry.txt so a local run
still produces the artifact.
"""

from pathlib import Path
import sys

ENTRY = (
    "Thank you for your message. I am out of office after 10,000 "
    "absurd prompts and will not be returning in pirate voice."
)

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path.cwd() / "output" / "entry.txt"


def write_entry() -> Path:
    """Write the entry to /output, falling back to ./output locally."""
    try:
        PRIMARY.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY.write_text(ENTRY, encoding="utf-8")
        return PRIMARY
    except OSError:
        FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK.write_text(ENTRY, encoding="utf-8")
        return FALLBACK


def main() -> int:
    if not (1 <= len(ENTRY) <= 160) or not ENTRY.strip():
        print(f"entry fails gate: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
