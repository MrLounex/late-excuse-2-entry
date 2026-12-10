"""Funniest One-Line Excuse for Being Late entry for make.fun.

Writes one excuse line (within the 1-200 character limit) to
entry.txt inside $OUTPUT_DIR (default /output), then prints the
same line to stdout so the entry is visible in the run log too.

The entry is validated before anything is written: it must be
non-empty, fit on a single line, and stay within the limit.
"""
import os

ENTRY = (
    "Sorry I'm late: my GPS said 'recalculating' so many times I assumed "
    "it was having a crisis and stayed to support it emotionally."
)
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Return text unchanged if it is a valid one-line entry."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(cleaned)}"
        )
    return cleaned


def write_entry(text: str, out_dir: str) -> str:
    """Write text plus a trailing newline to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main() -> None:
    """Validate ENTRY, write it to entry.txt, and echo it."""
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)
    print(entry)


if __name__ == "__main__":
    main()
