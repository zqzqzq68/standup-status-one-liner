#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent,
to /output/entry.txt. The line reports what was shipped, what is being
worked on now, and what is blocking it, in 159 characters.
"""

import os

LINE = "Shipped 1,204 tests: 1,200 green, 3 flaky, 1 possibly sentient. Now: negotiating with the linter about my feelings. Blocked: an ASAP ticket, no date, no owner."


def main() -> None:
    # The gate accepts 1 to 160 characters; keep the line inside it.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
