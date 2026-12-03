#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original office-life joke (one line, <= 200 chars) to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

JOKE = (
    "My boss set his out-of-office to 'on annual leave' "
    "but he's been replying to emails faster than when he's actually here."
)


def main() -> None:
    # Gate guard: the entry must be one line, 1-200 UTF-8 chars, non-blank.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 200 and JOKE.strip(), (
        "entry violates the 1-200 char one-line gate"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
