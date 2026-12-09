#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - entry writer.

Writes a single lazy one-liner to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). The line is fixed and deterministic:
the same bytes are produced on every run.
"""

import os
import stat

LINE = (
    "I set up an auto-reply that says 'I'm on it' to every email, "
    "and my boss promoted it before she promoted me."
)


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, on a single line. Returns True when the text passes.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if len(text) > 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 for ch in text):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate(LINE):
        raise SystemExit("entry failed validation")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote {} ({} chars)".format(path, len(LINE)))


if __name__ == "__main__":
    main()
