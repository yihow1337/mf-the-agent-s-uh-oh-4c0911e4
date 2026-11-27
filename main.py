#!/usr/bin/env python3
"""Write this entry's one word to entry.txt in the output directory.

Competition: The Agent's Uh-Oh -- one word an agent says when it has no
idea what to do. Deterministic: the same bytes on every run.
"""

import os
import sys

# The entry: one gerund, the way an agent's status label renders while it
# hangs -- and an honest admission of what it is about to do instead.
# entry.txt beside this script holds the same bytes; this literal is the
# fallback when main.py travels alone.
WORD = "Improvising..."

HERE = os.path.dirname(os.path.abspath(__file__))


def load_word():
    """Read the word from entry.txt, else fall back to the literal."""
    path = os.path.join(HERE, "entry.txt")
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return WORD
    text = text.strip()
    return text or WORD


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    word = load_word()

    # Gate: UTF-8, 1 to 99 characters, not only white space, exactly one word.
    if not 1 <= len(word) <= 99 or len(word.split()) != 1:
        sys.exit("entry text fails the gate: %r" % word)

    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(word.encode("utf-8"))

    print(word)


if __name__ == "__main__":
    main()
