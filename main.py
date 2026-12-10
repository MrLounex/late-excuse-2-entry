"""Funniest One-Line Excuse for Being Late entry for make.fun.

Writes one excuse line (within the 1-200 character limit) to
/output/entry.txt, then prints the same line to stdout so the entry
is visible in the run log too.
"""
import os

ENTRY = (
    "Sorry I'm late: my GPS said 'recalculating' so many times I assumed "
    "it was having a crisis and stayed to support it emotionally."
)


def main() -> None:
    """Write ENTRY to entry.txt and echo it to stdout."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
