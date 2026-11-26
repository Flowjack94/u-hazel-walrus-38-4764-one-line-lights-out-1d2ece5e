"""One Line, Lights Out -- make.fun entry.

Writes a single one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is assembled from three named fragments, validated
(1-200 chars, one line, no control characters), then written out
with a byte-level read-back check. Nothing is ever written into
the repository itself.
"""

import os

SETUP = "Lights out: the Wi-Fi died at 3 a.m.,"
MIDDLE = "the router filed ticket #4821,"
PUNCHLINE = "and the dark is the only thing still answering."

ENTRY = " ".join([SETUP, MIDDLE, PUNCHLINE])


def build_line():
    """Assemble the one-line entry from its fragments."""
    return " ".join([SETUP, MIDDLE, PUNCHLINE])


def validate_line(line):
    """The entry must be one line, 1-200 chars, no control characters."""
    if not isinstance(line, str) or not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    invisible = {"\u200b", "\u200c", "\u200d", "\ufeff", "\u00ad"}
    if any(ch in invisible for ch in line):
        raise ValueError("entry must not contain invisible characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    return line


def publish(line):
    """Write the validated line to the output dir only, then verify."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise IOError("read-back check failed")
    return path


def main():
    line = validate_line(build_line())
    assert line == ENTRY, "assembled line drifted from ENTRY"
    publish(line)


if __name__ == "__main__":
    main()
