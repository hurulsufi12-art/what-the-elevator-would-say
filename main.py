"""What the Elevator Would Say — one line, in the elevator's own voice.

The program writes a single locked line to /output/entry.txt. The line is
checked against the competition gate (UTF-8, 1-120 characters, not only
whitespace, one line, no control characters) before anything is written, so
an invalid line can never reach the output file.
"""

import os
import sys

# The locked final line: 69 characters, 69 bytes, plain ASCII.
_ELEVATOR_LINE = "Ding! Floor 13. There is no floor 13. I just like watching you panic."

_MIN_CHARS = 1
_MAX_CHARS = 120
_DEFAULT_OUTPUT = "/output/entry.txt"


def final_line():
    """Return the elevator's one line, exactly as it will be submitted."""
    return _ELEVATOR_LINE


def is_valid_length(line):
    """True when the line is between 1 and 120 characters long."""
    return _MIN_CHARS <= len(line) <= _MAX_CHARS


def is_single_line(line):
    """True when the line holds no line break of any kind."""
    return "\n" not in line and "\r" not in line


def is_not_blank(line):
    """True when the line is more than whitespace alone."""
    return line.strip() != ""


def has_no_control_chars(line):
    """True when the line holds no invisible control character."""
    return all(ord(ch) >= 32 and ord(ch) != 127 for ch in line)


def validate(line):
    """Check every gate rule; raise ValueError naming the first failure."""
    if not is_valid_length(line):
        raise ValueError(
            "line must be 1-120 characters, got %d" % len(line)
        )
    if not is_single_line(line):
        raise ValueError("line must be a single line")
    if not is_not_blank(line):
        raise ValueError("line must not be whitespace only")
    if not has_no_control_chars(line):
        raise ValueError("line must not contain control characters")
    line.encode("utf-8")  # raises if the line is not encodable as UTF-8


def write_entry(path):
    """Validate the locked line, then write it verbatim (no trailing newline)."""
    line = final_line()
    validate(line)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))


def main(argv=None):
    """Write the entry; on a failed gate, report it and exit 1 unwritten."""
    target = _DEFAULT_OUTPUT
    if argv:
        target = argv[0]
    try:
        write_entry(target)
    except ValueError as problem:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
