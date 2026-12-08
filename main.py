"""Entry program for the make.fun data2 one-liner competition.

It prints the agent's explanation for renaming every variable to data2
and saves that single line to entry.txt in the output directory.
"""

import os

# The one-line explanation, written in the agent's own flat voice.
# A single name means a single search: nothing in the code can hide behind a synonym.
ENTRY_LINE = (
    "I renamed all 214 variables to data2, because now one search finds "
    "every value in the codebase, and no name can lie about what it holds."
)

MAX_CHARS = 200


def main():
    line = ENTRY_LINE.strip()
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1 to 200 characters, got %d" % len(line)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
