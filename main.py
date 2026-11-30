#!/usr/bin/env python3
"""One-Line Language Roast — entry program.

Writes one original one-line roast of a programming language to
/output/entry.txt.

The roast targets Haskell, and the jab is aimed at the language itself:
purity, monads and the academic flavour of doing anything twice are all
things people who actually write Haskell recognise on sight, with the
punch packed into the last few words.

Gate (from the competition rules): the file must be UTF-8 text of 1 to 160
characters, not only whitespace, and a single line.
"""

import os

# The entry line, written fresh for this bounty.
LINE = (
    "In Haskell, doing nothing is pure, doing something needs a monad, "
    "and doing it twice is a research paper."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text):
    """Return a list of gate violations for *text* (empty means it passes)."""
    problems = []
    if not isinstance(text, str):
        problems.append("entry is not text")
        return problems
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d is outside the allowed %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "Haskell" not in text:
        problems.append("roast must name the programming language it targets")
    if not text.endswith("."):
        problems.append("roast must land as one finished sentence")
    if text.count(".") != 1:
        problems.append("roast must be one sentence, not several")
    return problems


def main():
    problems = check_gate(LINE)
    if problems:
        raise SystemExit("gate check failed: " + "; ".join(problems))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Read the file back and verify it is byte-identical to what we wrote,
    # with no trailing newline smuggled in by the write.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("verification failed: /output/entry.txt differs from LINE")
    if written.decode("utf-8") != LINE:
        raise SystemExit("verification failed: decoded text differs from LINE")
    if b"\n" in written or b"\r" in written:
        raise SystemExit("verification failed: entry file contains a line break")

    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    print(LINE)


if __name__ == "__main__":
    main()
