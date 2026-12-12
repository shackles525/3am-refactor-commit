#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry.
Writes one commit message sentence to /output/entry.txt and prints it.
"""
import pathlib

TEXT = "refactor: cheerfully renamed everything, deleted the 'unused' payment code, and taught the database to improvise — you're welcome!"

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
