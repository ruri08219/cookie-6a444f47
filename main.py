#!/usr/bin/env python3
"""Entry program for the Last Cookie Excuse one-line comedy bout.

The joke is a tiny chain reaction set at 11:57: the carolers reach
their highest note, the plate trembles on the table, and the final
cookie glides straight into the narrator's waiting mouth. The program
stores that single sentence as entry.txt and echoes it to stdout.

Storage is done in two steps so a reader never sees a half-written
file: the text lands in a scratch file first, receives readable
permissions, and is then renamed over the destination in one move.
Passing --output-dir=PATH redirects the destination for local runs;
without it the program prefers /output and otherwise falls back to a
folder named output beside the current working directory.
"""

import os
import sys
import tempfile

LINE = "At 11:57 the carolers hit the high note, the plate rattled, and the last cookie slid straight into my open mouth."


def pick_directory(arguments):
    """Resolve where entry.txt belongs for this invocation."""
    for token in arguments:
        if token.startswith("--output-dir="):
            return token.partition("=")[2]
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def store_line(folder):
    """Place LINE into folder/entry.txt atomically; return its path."""
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    handle, scratch = tempfile.mkstemp(dir=folder, prefix=".cookie-", suffix=".part")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(LINE)
        os.chmod(scratch, 0o644)
        os.replace(scratch, destination)
    except BaseException:
        try:
            os.unlink(scratch)
        except OSError:
            pass
        raise
    return destination


def run(arguments=None):
    """Write the entry file, then print the line for the caller.

    The gate accepts 1 to 120 characters; the stored sentence sits
    comfortably inside that window at 113 characters.
    """
    store_line(pick_directory(arguments or []))
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    run(sys.argv[1:])
