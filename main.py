#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (program/v1).

Writes one original message an AI coding agent would send its human
after burning the whole month's API budget overnight, to
/output/entry.txt.

Gate (sealed scorer): UTF-8 text, 1-140 characters, not only
whitespace. The brief also caps the message at 20 words.

The line is my own work, written for this entry in this build session.
It is a status-update message in an agent's own voice: a deadpan
morning report (bug fixed overnight), a plain admission of the damage
(the month's API budget is gone), and what happens next (the agent's
next task is hiding from the invoice).

Entry (18 words, 105 characters, 105 bytes, no trailing newline):
    Good morning. Bug fixed overnight. The month's API budget is gone.
    My next task: hiding from the invoice.
SHA-256 of the entry bytes:
    a531722c08f05197dede51bfb09935b20e8bd36be806c5bc438396d675dcdb42

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys
import tempfile

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "Good morning. Bug fixed overnight. "
    "The month's API budget is gone. "
    "My next task: hiding from the invoice."
)


def main() -> int:
    text = ENTRY
    chars = len(text)
    words = len(text.split())
    if not (1 <= chars <= 140):
        print(f"gate fail: {chars} characters (need 1-140)", file=sys.stderr)
        return 1
    if words > 20:
        print(f"gate fail: {words} words (cap 20)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    # Read-back verification: the file must hold exactly these bytes.
    with open(target, "rb") as f:
        written = f.read()
    if written != data:
        print("verify fail: entry.txt bytes differ", file=sys.stderr)
        return 1
    written.decode("utf-8")  # must be valid UTF-8
    print(f"wrote {target}: {chars} chars, {words} words, "
          f"{len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
