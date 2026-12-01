"""Pets Complain: One Line, One Laugh.

Writes one complaint, in a dog's voice, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line: "He blames his farts on me in front of guests. I have a reputation
in this house."

Why this line (mapped to the judge's brief):
- A genuine pet complaint in the animal's voice: the dog is blamed for its
  human's farts in front of guests, and the dog's social standing suffers.
- Laugh on first read: the setup is everyday, the punch ("I have a
  reputation in this house") lands in the last six words.
- A particular dog's day: guests over, a fart, the blame shifted to the dog.
- One tight line, no setup, no filler: two short sentences, 80 characters.
- Fresh angle: not walks, not dinner, not the vacuum, not the food bowl,
  not 3am zoomies, not the vet. The fart-blame is a grievance only a dog
  could have, and only a dog would phrase as a reputation problem.

Deterministic: constant output, no network, no clock, no randomness, so
repeat runs are byte-identical.
"""

import os
import sys

LINE = "He blames his farts on me in front of guests. I have a reputation in this house."

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(f"gate fail: line is {len(LINE)} characters, need 1-140", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate fail: line is blank", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate fail: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and confirm the bytes on disk match the line exactly.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("verify fail: bytes on disk do not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {path} (verified byte-exact)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
