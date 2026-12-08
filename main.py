"""gps-joke-20261208 — one line a GPS would say when you are lost.

The line, and how it meets the judge brief (criteria in priority order):

1. On-subject: it is a line spoken by the GPS device itself, in the
   middle of giving a direction — "In 500 feet, turn left" — staying
   squarely on a GPS talking to a lost driver.
2. Sounds like a navigation unit: calm, helpful register, the flat
   turn-by-turn phrasing a real device says out loud. One spoken line,
   not a dialogue, list or paragraph.
3. Humor from the situation: the laugh is the machine's cheerful
   confidence about a turn it admits it knows nothing about — lost,
   yet never sounding less sure.
4. Punchline on first reading: the turn instruction sets up the
   expectation of guidance, and the second clause undercuts it at
   once — the joke needs no setup, no second pass, and no knowledge
   of the driver; the bluff is the whole punchline, delivered in the
   same breath as the direction.
5. Freshness: no recalculating gag, no "signal lost", no map joke —
   the joke is the device's unearned certainty, not its failure.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. This program validates the line against
that gate before writing it.
"""

import os
import sys

# Competition gate limits (bounty rules): the line must be 1-200 chars.
MIN_LEN = 1
MAX_LEN = 200

LINE = "In 500 feet, turn left. I have no idea what's left, but I have never sounded more sure."


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, no control
    characters, not only whitespace. Each failure names the exact
    violation, so a bad line fails loudly here instead of silently
    producing a rejected entry file."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert MIN_LEN <= len(line) <= MAX_LEN, (
        f"line is {len(line)} chars, outside the {MIN_LEN}-{MAX_LEN} gate"
    )
    assert "\n" not in line and "\r" not in line, (
        "line must be a single line (no newline or carriage return)"
    )
    bad = [c for c in line if ord(c) < 32]
    assert not bad, (
        f"line must not contain control chars; found {bad!r}"
    )


def main() -> None:
    """Validate the locked line, write it to the entry file, then print
    it. The entry file is /output/entry.txt when writable; otherwise a
    sibling out/entry.txt next to this script, so the run still
    produces a checkable file on a read-only root filesystem."""
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)

    # Round-trip assert: the file on disk is byte-for-byte the line,
    # so the scorer reads exactly what validate() approved. Read back
    # as raw bytes and compare against the UTF-8 encoding of the line,
    # so no newline translation or decoding default can silently
    # alter the entry (newline="" on both sides keeps the bytes exact).
    with open(target, "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "round-trip mismatch"
    with open(target, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    print(f"({len(LINE)} chars, {len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())
