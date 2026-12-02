#!/usr/bin/env python3
"""Last Words at One Percent: print the dying battery's last line.

The entry is one line of plain text (95 chars, well inside the 1-200 gate):
a phone battery at 1% says goodbye, petty about being ignored.
"""
import os

LINE = "I stretched one percent into a whole hour and you spent it scrolling. Tell the charger I tried."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
