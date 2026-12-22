#!/usr/bin/env python3
"""Emit the one-line entry for the Your Phone at 3% comedy contest.

The entry is spoken by the dying phone itself: one counted piece of
private surveillance only the phone would know (63 notifications muted
today), then the turn -- at 3% the phone becomes the one thing its
owner can never unmute. The program validates the line against the
competition gate (1-140 characters, one line, plain ASCII, no tabs)
before writing it atomically to the output directory.
"""

import os
import sys
import tempfile

MAX_CHARS = 140
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The line is built from two beats: the owner's ritual as the phone
# counted it (muting notifications all day) and the polite threat that
# reverses it (the phone joins the muted, permanently). Keeping them
# as separate constants makes the structure explicit and lets render()
# validate the exact joined string that gets submitted.
RITUAL = "You muted 63 notifications today;"
TURN = "at 3%, I'm about to become the only one you can't unmute."

ENTRY = RITUAL + " " + TURN


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    return problems


def render():
    """Join the ritual and the turn, then validate the combined line.

    Raises ValueError listing every gate violation, so a bad edit to
    either beat fails loudly instead of producing a silent bad entry.
    """
    line = RITUAL + " " + TURN
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
