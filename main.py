"""One-line entry: a single funny line that stands on its own.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = "My bank account and I are in a long-distance relationship \u2014 mostly distance."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
if not out_dir:
    raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
