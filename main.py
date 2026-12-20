#!/usr/bin/env python3
"""Sum of squares of the even integers on one line.

Reads the single input file the grader mounts (MAKEFUN_INPUT_DIR, else
/input) and writes the answer to the matching file in the output
directory (MAKEFUN_OUTPUT_DIR, else /output). With no input directory
present, falls back to standard input / standard output so the program
also behaves exactly as the brief describes when run by hand.

Parity is read from each token's last digit byte, so odd integers --
including 1,000-digit ones -- are never converted at all. Only even
tokens go through int(), which keeps the arithmetic exact for
arbitrarily large integers. A token whose last digit is even but whose
value is zero contributes nothing and is skipped too.
"""

import os
import sys

# Last-digit bytes that make a decimal integer even: 0, 2, 4, 6, 8.
_EVEN_LAST = frozenset(b"02468")


def solve(data):
    """Return the sum of squares of the even integers in *data* (bytes)."""
    total = 0
    even_last = _EVEN_LAST
    for token in data.split():
        if token[-1] in even_last:
            value = int(token)
            if value:
                total += value * value
    return total


def _single_file(directory, suffix):
    """Return the one file in *directory* ending with *suffix*, or None."""
    try:
        names = os.listdir(directory)
    except OSError:
        return None
    matches = sorted(name for name in names if name.endswith(suffix))
    if len(matches) != 1:
        return None
    return os.path.join(directory, matches[0])


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    input_path = _single_file(input_dir, ".in")
    if input_path is None:
        # No mounted case: behave as the brief says, stdin to stdout.
        answer = solve(sys.stdin.buffer.read())
        sys.stdout.write(str(answer) + "\n")
        return 0
    with open(input_path, "rb") as handle:
        answer = solve(handle.read())
    stem = os.path.basename(input_path)[: -len(".in")]
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, stem + ".out")
    with open(output_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(str(answer) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
