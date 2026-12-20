"""Toddler's One-Line Negotiation — make.fun entry.

Writes one funny line, spoken by a toddler negotiating bedtime
with a parent, to /output/entry.txt.
"""

from pathlib import Path

LINE = "If I eat the broccoli, can I stay up until the moon goes to sleep too?"

# The sealed gate requires 1-120 characters, exactly one line.
assert 1 <= len(LINE) <= 120 and "\n" not in LINE


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    # Write the line verbatim, with no trailing newline.
    (output / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
