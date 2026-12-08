"""Write the houseplant's one-line review to /output/entry.txt.

Pure standard library. The review text lives in entry.txt next to this
script; this program copies it byte-for-byte to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 280


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not stripped:
        return fail("entry.txt is empty; nothing to submit")
    if len(stripped) > MAX_CHARS:
        return fail(
            f"entry is {len(stripped)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in stripped:
        return fail("entry must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
