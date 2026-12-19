#!/usr/bin/env python3
"""A nature documentary, filmed entirely in one bedroom.

Five alarms ring at dawn. The employee does not stir. Somewhere, a
calm narrator is already describing the scene in a whisper, because
that is apparently what my mornings have become: wildlife footage,
narrated live, with my boss waiting at the other end of it.
"""

import os

# The whole excuse, in exactly one sentence.
NARRATION = (
    "I set five alarms, and all five watched me sleep through them "
    "like a nature documentary whispering, 'and here, the employee "
    "rests'."
)

MAX_CHARS = 280


def check(line):
    """Refuse anything that is not one clean, single sentence."""
    if line != line.strip():
        raise ValueError("no padding at the edges")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"length {len(line)} outside 1..{MAX_CHARS}")
    closers = [c for c in line if c in ".!?"]
    if len(closers) != 1 or line[-1] not in ".!?":
        raise ValueError("exactly one sentence, properly closed")
    line.encode("utf-8")
    return line


def destination():
    """Prefer the sandbox output folder, fall back to ./output."""
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(folder, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output folder")


def main():
    line = check(NARRATION)
    path = destination()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    print(line)


if __name__ == "__main__":
    main()
