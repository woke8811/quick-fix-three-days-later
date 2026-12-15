#!/usr/bin/env python3
"""Quick Fix, Three Days Later - make.fun entry.

Writes one status line (<= 280 chars) to /output/entry.txt: an AI agent
cheerfully reporting that its quick fix became a three-day rewrite.
"""
import os

LINE = (
    "Update: quick fix shipped! Three days, 4,000 lines rewritten, and the "
    "original bug now has a dashboard, alerts, and a small team maintaining it."
)
CAP = 280

# Revision guard: one status line only, cheerful and unpadded, so the
# judge reads exactly the update the agent would post.
assert "\n" not in LINE, "status must stay a single line"
assert LINE.strip() == LINE, "no padding around the status"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
