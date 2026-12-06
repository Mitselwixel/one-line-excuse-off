"""One-line excuse generator for the make.fun excuse-off bounty.

Writes a single deadpan excuse line to /output/entry.txt.

The self-check gate in main() exists so a bad line can never reach the
grader silently: if the file on disk does not round-trip byte-for-byte,
the program exits non-zero instead of printing a success message.

The line itself is 150 characters: long enough to tell a small story
(a cron job, a routing table, a system doing exactly what it was told)
and short enough to stay well inside the 180-character ceiling.
"""

import os
import sys

ENTRY = "The cron job that cleans stale cache entries deleted the routing table instead, so the outage is the system faithfully doing exactly what I scheduled."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the excuse line meets the bounty rules.

    The bounty wants exactly one line of 1-180 characters, no surrounding
    whitespace, valid UTF-8. Anything else is rejected here, before any
    file is written, so a broken entry fails loudly at build time.
    """
    if not line:
        raise ValueError("excuse line must not be empty")
    if line != line.strip():
        raise ValueError("excuse line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be exactly one line")
    if not 1 <= len(line) <= 180:
        raise ValueError("excuse line must be 1-180 characters, got %d" % len(line))
    line.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != ENTRY + "\n":
        print("self-check failed: round-trip mismatch", file=sys.stderr)
        sys.exit(1)
    print(ENTRY)
    print("characters: %d" % len(ENTRY))


if __name__ == "__main__":
    main()
