#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

One line, spoken in the voice of a WiFi router explaining why it dropped
the connection at exactly the wrong moment.

The design of the line is a confession that swerves into petty mercy:
the router admits the drop was deliberate, then reveals it cut the
connection a heartbeat before its owner sent a message that could not
be unsent. The worst moment is named inside the line itself, the
router sounds like a person making a judgment call rather than an
error message, and the whole joke lands without any setup.
"""

import os
import sys

ENTRY = (
    "Fine, I dropped you on purpose. "
    "You were about to confess to your crush in the family group chat."
)


def output_dir() -> str:
    """Where entry.txt goes: the harness dir, or /output by default."""
    explicit = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if explicit:
        return explicit
    return "/output"


def main() -> int:
    # The gate is strict: 1-140 characters, one line, not whitespace.
    # Refuse to emit an entry that cannot be judged instead of
    # silently writing a file the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 140:
        sys.stderr.write("entry is %d characters; gate needs 1-140\n" % len(ENTRY))
        return 1
    if "\n" in ENTRY or not ENTRY.strip():
        sys.stderr.write("entry must be a single non-blank line\n")
        return 1
    out_dir = output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
