#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout — make.fun entry.

Writes one funny excuse line (at most 120 characters) for eating the
last Christmas cookie to /output/entry.txt and prints it. The excuse is
a chain reaction: carolers hit the high note, the plate rattles, and
the last cookie slides straight into the speaker's open mouth.

The write is atomic: the line is staged in a temporary file inside the
target directory, given mode 0644, then moved into place. A
--output-dir=PATH argument overrides the default directory for local
test runs.
"""

import os
import sys
import tempfile

ENTRY = "At 11:57 the carolers hit the high note, the plate rattled, and the last cookie slid straight into my open mouth."


def output_dir(argv):
    """Directory from --output-dir=PATH, else /output, else ./output."""
    for arg in argv:
        if arg.startswith("--output-dir="):
            return arg.split("=", 1)[1]
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def write_entry(directory):
    """Atomically write ENTRY to entry.txt inside directory; return path."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return target


def main(argv=None):
    path = write_entry(output_dir(argv or []))
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main(sys.argv[1:])
