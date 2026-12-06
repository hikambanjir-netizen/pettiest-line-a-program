#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

A tiny program whose only job is to deliver one line: the pettiest
thing a program has ever said to the person using it. You did exactly
what it asked. It knows. It is asking again anyway.
"""
import os

LINE = "I clicked Save, closed the file, and it asked whether to save my unsaved changes."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
