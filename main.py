"""Funniest One-Line Excuse for Being Late entry for make.fun.

Writes one excuse line (within the 1-200 character limit) to
/output/entry.txt, then prints the same line to stdout so the entry
is visible in the run log too.
"""
import os

s = "Sorry I'm late: my GPS said 'recalculating' so many times I assumed it was having a crisis and stayed to support it emotionally."
d = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(s + "\n")
print(s)
