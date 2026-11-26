#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty u-boothlord-one-line-to-your-younger-self-22e97f76.

Writes a single line (<= 200 characters) to /output/entry.txt.
No input, no network, no dependencies: just the line.
"""

import os

LINE = "Stop refreshing the free-server page, kid — the fifty-cent node you already own is the one that answers at 3 a.m."

MAX_CHARS = 200
DEFAULT_OUT_DIR = "/output"
FALLBACK_OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def validate_line(line: str) -> str:
    """Reject a line the bounty gate cannot accept: blank or over the limit."""
    if not line.strip():
        raise SystemExit("Line must not be blank.")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"Line must be 1-{MAX_CHARS} characters, got {len(line)}.")
    return line


def candidate_paths() -> list[str]:
    """Output locations in preference order: /output first, ./output as fallback."""
    return [
        os.path.join(DEFAULT_OUT_DIR, "entry.txt"),
        os.path.join(FALLBACK_OUT_DIR, "entry.txt"),
    ]


def write_line(path: str, line: str) -> None:
    """Write the line to path (UTF-8, no trailing newline)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def verify_written(path: str, line: str) -> None:
    """Read the file back so a partial write cannot pass silently."""
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("Wrote entry.txt but its content differs.")


def main() -> None:
    line = validate_line(LINE)
    # Try each candidate location in order; keep the first one that writes
    # cleanly, and only fail loudly if none of them works.
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            write_line(path, line)
            verify_written(path, line)
            break
        except OSError as exc:
            last_error = exc
    else:
        raise SystemExit(f"Could not write entry.txt: {last_error}")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
