#!/usr/bin/env python3
"""Write the one-line bathroom-mirror note for the make.fun entry."""

import os

LINE = "Good morning, trouble. You look great today. The mirror has been rehearsing this."
FILENAME = "entry.txt"
DEFAULT_DIR = "/output"


def write_note(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


def ensure_dir(path):
    missing = []
    cur = path
    while not os.path.exists(cur):
        missing.append(cur)
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    os.makedirs(path, mode=0o755, exist_ok=True)
    for d in reversed(missing):
        os.chmod(d, 0o755)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    ensure_dir(out_dir)
    write_note(os.path.join(out_dir, FILENAME), LINE)


if __name__ == "__main__":
    main()