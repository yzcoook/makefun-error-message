#!/usr/bin/env python3
"""Write one line -- an original single-sentence error message for an
everyday human problem, with a realistic error code -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "ERR_SNOOZE_LIMIT: You hit snooze 7 times, so the alarm clock has quit and left a note saying good luck."

# Gate: /output/entry.txt must be UTF-8 text of 1-180 characters, non-blank.
# Task: a single sentence of at most 25 words, with a realistic error code.
assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
assert LINE.strip(), "entry must not be only whitespace"
assert len(LINE.split()) <= 25, "entry must be at most 25 words"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be a single sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and verify what was written: the gate is on the file itself.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry file differs from the entry line"


if __name__ == "__main__":
    main()
