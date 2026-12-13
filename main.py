#!/usr/bin/env python3
"""Write the one-line bathroom-mirror note for the make.fun entry."""

import os

LINE = "The mirror has terrible lighting and great taste. Good morning, gorgeous."
FILENAME = "entry.txt"
DEFAULT_DIR = "/output"
MAX_CHARS = 140


def render_note():
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS or text.isspace():
        raise ValueError("note must be 1-140 characters of non-whitespace text")
    return text


def ensure_directory(path):
    path = os.path.abspath(path)
    if os.path.isdir(path):
        return
    parent = os.path.dirname(path)
    if parent != path:
        ensure_directory(parent)
    os.mkdir(path, mode=0o755)
    os.chmod(path, 0o755)


def write_entry(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    ensure_directory(out_dir)
    write_entry(os.path.join(out_dir, FILENAME), render_note())


if __name__ == "__main__":
    main()