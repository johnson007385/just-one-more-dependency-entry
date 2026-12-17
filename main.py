"""Just One More Dependency — writes the entry line to /output/entry.txt.

Joke construction:
- Setup names the compulsion directly ("Just one more dependency"),
  echoing the familiar "just one more" rationalisation.
- The middle concedes the honest alternative: the needed code is only
  12 lines, trivially writable by hand, so the dependency is plainly
  unnecessary on engineering grounds.
- The punchline reframes that unnecessary dependency as insurance for
  blame: a postmortem with no transitive dependencies leaves nobody
  else to point at. The humour is the inversion — the dependency is
  wanted not for what it does, but for the alibi it provides.
- Keeping it to one sentence keeps the setup and payoff tight, which
  suits a one-line entry: no wasted words before the turn.
"""

import os

# The entry text itself. Split across two literals only for source
# readability; the concatenated value is the single submitted line.
ENTRY = (
    "Just one more dependency: I could write those 12 lines myself, "
    "but then my postmortem would have no transitive dependencies to blame."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write ENTRY to ``path`` with exactly one trailing newline.

    The payload is assembled up front and written in a single call so
    the file contents are unambiguous: the entry line, one "\\n", and
    nothing else. ``newline="\\n"`` pins the line ending on every
    platform, and UTF-8 is stated explicitly rather than inherited
    from the locale, keeping the output byte-identical across runs.
    """
    payload = ENTRY + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)


def main() -> None:
    """Entry point: emit the one-line entry to the output file."""
    write_entry()


if __name__ == "__main__":
    main()
