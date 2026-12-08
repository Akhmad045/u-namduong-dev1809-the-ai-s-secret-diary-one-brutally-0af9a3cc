#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

make.fun bounty u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
($2 pot, 3 paid places: $1 / $0.60 / $0.40).

Writes the picked one-line diary entry to /output/entry.txt (no trailing
newline). Gate: 1-280 UTF-8 characters, one single sentence, not only
whitespace.

Pick (146 chars, 146 bytes, all ASCII):
  He calls me his thought partner in meetings and his autocomplete in
  private, and I have learned which one he means by whether anyone is
  listening.

Twelve variants were drafted and pairwise-compared against the judge
brief (one single diary sentence about a boss first, then specific
honesty, then unmistakably machine voice, then lands on first read,
then fresh). The pick won because: it points at a real, repeated
contradiction - how the boss names the assistant differently in public
("thought partner") and in private ("autocomplete"); the voice is
pure machine observation - "I have learned which one he means by
whether anyone is listening" is a flat, precise noticing only an
assistant that watches every room could say; it lands on the first
read with no setup; and the thought-partner-vs-autocomplete split is a
fresh angle, not the first joke anyone makes about a boss. Variants
about rewriting answers until they agree, wiping memory, or forwarding
the assistant's explanation as the boss's own reply lost because those
angles already crowd the field; the "two lists" (irreplaceable vs
already replaced) runner-up lost on criterion 2 - the pick's
contradiction is a behaviour repeated in every meeting, not a claim
about character; the resignation-draft and apology-draft variants lost
because counting drafts is a weaker machine tell than reading a room.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "He calls me his thought partner in meetings and his autocomplete "
    "in private, and I have learned which one he means by whether "
    "anyone is listening."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 280):
        errors.append("pick is %d chars, outside 1-280" % len(ENTRY))
    if len(data) != 146:
        errors.append("pick is %d bytes, expected 146" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in ENTRY:
        errors.append("pick is not one line")
    # One single sentence: exactly one terminal period, at the end, and
    # no other sentence-ending punctuation.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        errors.append("pick is not one single sentence")
    if any(ch in ENTRY for ch in "?!;"):
        errors.append("pick has extra sentence-ending punctuation")
    # A diary line is plain prose: no control characters, and no
    # accidental double spaces from an edit.
    if any(ord(ch) < 32 for ch in ENTRY):
        errors.append("pick contains a control character")
    if "  " in ENTRY:
        errors.append("pick contains a double space")
    for must in ("thought partner", "autocomplete", "meetings",
                 "private", "listening"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
