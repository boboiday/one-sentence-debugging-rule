"""Emit a single debugging rule for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "When a total stops at exactly 100, 1,000, or one page, "
    "stop debugging the data: log fetched vs expected at each "
    "boundary and find the silent limit."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Round-number totals deserve suspicion before the records do.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must stay within the bounty gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
