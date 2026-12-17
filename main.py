# SPDX-License-Identifier: MIT
"""Write the one-line excuse for the last Christmas cookie."""

import os

# Tightened for timing: the date does the work, the agreement lands last.
LINE = (
    "Grandma said 'help yourself' in 2019. "
    "I was just honoring a long-standing agreement."
)
assert 1 <= len(LINE) <= 120


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
