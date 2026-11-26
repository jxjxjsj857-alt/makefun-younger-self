#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty u-boothlord-one-line-to-your-younger-self-22e97f76.

Writes a single line (<= 200 characters) to /output/entry.txt.
No input, no network, no dependencies: just the line.
"""

import os

LINE = "Stop refreshing the free-server page, kid — the fifty-cent node you already own is the one that answers at 3 a.m."


def main() -> None:
    # The gate only accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace. Fail loudly instead of writing an entry that cannot win.
    if not LINE.strip() or len(LINE) > 200:
        raise SystemExit(f"Line must be 1-200 characters, got {len(LINE)}.")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Read back and confirm the file holds exactly the line, so a partial
    # or failed write cannot pass silently.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("Wrote entry.txt but its content differs.")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
