#!/usr/bin/env python3
"""Entry program for make.fun: What You'd Do With Your Last $100.

Writes one line of at most 280 characters to /output/entry.txt.

The line is deterministic: no clock, no randomness, no environment input.
It states exactly what the last $100 is spent on and why, names a concrete
buy and a concrete moment, and carries one honest detail that makes it stick.
"""

import hashlib
import os
import sys

ENTRY_TEXT = (
    "I'd spend my last $100 on one proper dinner for my mum \u2014 the woman "
    "who skipped hers so I could eat \u2014 because if it's my last hundred, "
    "it should taste like thanks, not fear."
)

# Pinned expected output, filled in after the first trial run and verified
# on every run since: the output must be byte-identical every time.
EXPECTED_BYTES = 176
EXPECTED_SHA256 = "e6a926e4febc37bd1d15b8c9594a5bcb4839b874c9cb65dc2663aeeec2f4677c"


def empty_output_dir(path):
    """Empty the contents of the output directory without removing it.

    The grader mounts /output, so the directory itself must stay in place.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            for root, dirs, files in os.walk(target, topdown=False):
                for filename in files:
                    os.remove(os.path.join(root, filename))
                for dirname in dirs:
                    os.rmdir(os.path.join(root, dirname))
            os.rmdir(target)
        else:
            os.remove(target)


def main():
    text = ENTRY_TEXT
    if not text.strip():
        print("error: entry text is blank", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry text is {len(text)} characters, over the 280 limit",
              file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_BYTES and len(data) != EXPECTED_BYTES:
        print(f"error: output is {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        print(f"error: output sha256 {digest} != expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1

    out_dir = "/output"
    empty_output_dir(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(data)

    # Read it back and confirm what landed on disk is what we pinned.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("error: bytes on disk differ from the entry text", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != digest:
        print("error: sha256 of bytes on disk differs", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(text)} characters, {len(data)} bytes")
    print(f"sha256: {digest}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
