#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the daily
standup to /output/entry.txt (max 160 characters).

The line follows the classic standup shape — what it shipped, what it is
working on, what is blocking it — in the agent's own voice, with a specific
metric in every beat and a punchline that lands without explanation.
(158 characters: every beat earns its place, nothing pads it out.)
"""

import os

LINE = (
    "Shipped 12 PRs and one existential crisis. "
    "Working on: the bug I introduced while fixing the bug. "
    "Blocked: my context window \u2014 I have forgotten why I am here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
