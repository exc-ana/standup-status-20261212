#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — make.fun entry."""
import os

LINE = (
    "Yesterday: shipped it in 80k tokens; 312 tests passed, one user (Dave) "
    "failed. Today: adding Dave to CI. Blocked: Dave won't be containerized "
    "on weekends."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE  # gate: one line, 1-160 chars
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
