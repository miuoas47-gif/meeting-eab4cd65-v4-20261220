#!/usr/bin/env python3
"""Write one short excuse for missing a meeting to /output/entry.txt.

The bounty asks for a single English sentence of at most 20 words that an
employee could actually say to their boss. The program is deterministic:
it always writes the same line, with no arguments and no randomness.
"""

import os
import sys

# The joke, in one breath: a confession anyone could blurt out, a concrete
# picture (twenty minutes of confident nodding in the wrong room), then an
# escalating punchline -- the speaker did not just waste the time, they came
# away emotionally invested in another department's plumbing budget. It is
# specific instead of a traffic/alarm cliché, and it lands without needing
# a second sentence to explain itself.
EXCUSE = (
    "Sorry, I joined the wrong meeting, nodded for twenty minutes, and now "
    "I'm emotionally invested in another department's plumbing budget."
)

MAX_WORDS = 20
MAX_CHARS = 150


def check(line: str) -> None:
    """Enforce the brief: one English sentence, 20 words and 150 chars max."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"excuse is {len(words)} words, outside 1-{MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} characters, outside 1-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending in a period")
    if "\n" in line or line != line.strip():
        raise ValueError("excuse must be a single trimmed line")


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt atomically; return the path used."""
    candidates = [
        "/output",
        # Local runs may not be able to create /output; fall back beside the
        # script so the line is still produced and checkable.
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    ]
    last_error: OSError | None = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
            with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            out_path = os.path.join(out_dir, "entry.txt")
            os.replace(tmp_path, out_path)
            return out_path
        except OSError as exc:
            last_error = exc
    raise OSError(f"could not write entry.txt: {last_error}")


def main() -> int:
    check(EXCUSE)
    write_entry(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
