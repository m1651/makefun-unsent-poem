#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Writes exactly one poem to /output/entry.txt (or $OUTPUT_PATH when set,
for local testing). Standard library only, no network, deterministic.
"""

import os
import sys

POEM = """It lives in my drafts now, the message I never sent --
three lines I typed at 2 a.m., the screen's cold light
on my face, my thumb hovering over the blue arrow
like a held breath.

I wrote I'm sorry. I wrote I miss you.
I wrote the whole of it, then held backspace,
letter by letter, watching it unmake itself
until only the cursor blinked, patient as a pulse.

Some nights I open the draft again,
and the keyboard offers the words back --
I, miss, you -- as if my phone remembers
what my thumb refused.

It waits in the dark of a glass pocket,
a small unlit room where sorry stays unspent,
still warm from the hand that typed it.

Some messages aren't unsent. They're kept --
a lamp left burning in a house no one lives in.
"""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    # Gate self-check: 1-1000 characters, not only whitespace.
    if not (1 <= len(POEM) <= 1000):
        print(f"error: poem is {len(POEM)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if not POEM.strip():
        print("error: poem is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(POEM)

    # Read back and confirm the file matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != POEM:
        print("error: written file does not match the poem", file=sys.stderr)
        return 1

    print(f"wrote {len(POEM)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
