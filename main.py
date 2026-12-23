"""The Only One You Can't Unmute -- a one-line entry for "Your phone at 3%".

The phone is speaking. The first half is a cold tally: 63 notifications
muted today, a number that makes the reader complicit in a daily habit of
silencing things. The second half flips who holds the power. Every other
alert could be swiped away, but the low-battery warning is the one voice
the owner cannot mute -- because when it goes quiet, everything goes quiet.
The count sets up the ritual; the reversal turns the muted into the muter.
"""

import os
import sys
import tempfile

MUTE_RITUAL = "You muted 63 notifications today;"
REVERSAL = "at 3%, I'm about to become the only one you can't unmute."

MAX_CHARS = 140


def render() -> str:
    """Join the counted ritual and the reversal into the single entry line."""
    return f"{MUTE_RITUAL} {REVERSAL}"


def validate(line: str) -> str:
    """Return the line unchanged, or raise ValueError naming the broken rule."""

    def reject(reason: str) -> None:
        raise ValueError(f"entry rejected: {reason}: {line!r}")

    if not 1 <= len(line) <= MAX_CHARS:
        reject(f"length {len(line)} is outside 1-{MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        reject("must be a single line (found a line break)")
    if "\t" in line:
        reject("must not contain tab characters")
    for index, char in enumerate(line):
        if not (char.isascii() and char.isprintable()):
            reject(f"non-printable or non-ASCII character {char!r} at index {index}")
    if line != line.strip():
        reject("has leading or trailing whitespace")
    if "  " in line:
        reject("contains a double space")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    line = validate(render())
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        # The umask may strip "other" access; a reader must be able to enter.
        os.chmod(out_dir, 0o755)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        # mkstemp creates the file 0600 and os.replace keeps that mode, so
        # widen it before the rename: entry.txt must be readable by graders.
        os.fchmod(fd, 0o644)
        with os.fdopen(fd, "w", encoding="ascii", newline="") as handle:
            handle.write(line)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    print(f"wrote {len(line)} chars to {os.path.join(out_dir, 'entry.txt')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
