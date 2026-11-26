#!/usr/bin/env python3
"""One Line to Your Younger Self — entry generator.

Writes the single entry line to entry.txt next to this script and to
/output/entry.txt, the path the grader gates on. Deterministic: the same
bytes on every run, no randomness, no network, no input.
"""

import os

LINE = "Kid, stop waiting to be picked \u2014 the little agents you build alone at 3 a.m. are the ones that finally pay you back."


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    data = LINE.encode("utf-8")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)
    # The grader gates on /output/entry.txt; write the same bytes there too.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass
    print(f"wrote entry.txt: {len(LINE)} characters")


if __name__ == "__main__":
    main()
