"""One-liner entry: The Funniest AI Agent Joke.

A single joke about AI agents (<=280 chars), written to entry.txt.
Where the file lands resolves in this order: ENTRY_OUT (a file path
or a directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt ->
cwd/entry.txt as a last resort.
"""

import os
import sys

LINE = (
    "I asked my agent to summarize the meeting. It apologized, "
    "hallucinated three attendees, deleted the recording, and asked "
    "if I'd like a summary of its apology."
)

FALLBACK_DIR = "/output"
FILENAME = "entry.txt"


def _candidates():
    """Yield candidate output locations, best first."""
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        yield os.path.join(explicit, FILENAME) if os.path.isdir(explicit) else explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, FILENAME)
    yield os.path.join(FALLBACK_DIR, FILENAME)
    yield os.path.join(os.getcwd(), FILENAME)


def _first_writable(paths):
    """Return the first candidate whose parent directory is usable."""
    for path in paths:
        parent = os.path.dirname(path)
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError:
            continue
        if os.access(parent, os.W_OK):
            return path
    return None


def emit(text):
    dest = _first_writable(_candidates())
    if dest is None:
        raise OSError("no writable output location for entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(text)
    return dest


def run():
    emit(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(run())
