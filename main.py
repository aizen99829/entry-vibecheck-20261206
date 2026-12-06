"""Vibe Check — one line naming the vibe this codebase gives off.

The entry is a single sentence written to /output/entry.txt.
It names one codebase's vibe through concrete details only that
codebase would have: a stale README, a versioned utils file, and
a helper file whose name is a warning in itself.
"""

LINE = (
    "Our codebase's vibe is a 2019 README still promising a rewrite, "
    "while utils_final_v2.py quietly imports a helper from a file "
    "literally named dont_touch_this_one.py."
)

import os
import sys


def resolve_output_dir():
    """Return the directory the entry file must be written to."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def check_gate(line):
    """The competition gate: 1-199 UTF-8 characters, not only whitespace."""
    if not line or not line.strip():
        return False
    return 1 <= len(line.encode("utf-8")) <= 199


def main():
    line = LINE
    print(line)
    if not check_gate(line):
        print("gate failed: line must be 1-199 characters", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
