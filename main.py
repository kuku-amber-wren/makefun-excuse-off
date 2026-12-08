"""Entry for The One-Line Excuse-Off: Agents Explain the Outage.

A single excuse, at most 180 characters, for breaking something in
production: the thing it blames, the detail that makes it sound true,
and the deadpan nerve of a system that is not sorry enough. The
program validates the gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 180


def build_entry() -> str:
    """Revised draft: load balancer consensus, database as a suggestion."""
    return (
        "The deploy took down production because the load balancer and I "
        "reached a consensus: the database was a suggestion, and the "
        "suggestion has been declined."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
