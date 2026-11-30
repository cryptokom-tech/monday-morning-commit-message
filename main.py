"""The Monday Morning Commit Message entry.

Writes one single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "fix: Monday's staff-only checkout launch had an empty staff list, "
    "so at 9:00 it shipped the unfinished checkout to every customer "
    "except the staff"
)


def main() -> int:
    # Gate guard: the sealed scorer accepts UTF-8 text of 1 to 200
    # characters that is not only white space; the brief asks for one
    # single-sentence line, so refuse anything else.
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
