"""Two hours late, one perfect excuse: the text to the boss."""

from pathlib import Path

# The dream did the whole morning shift in convincing detail:
# getting ready, the commute, even answering the email.
FIRST_HALF = (
    "Sorry, I dreamed I got ready, commuted, and answered your email "
)
SECOND_HALF = (
    "— apparently my brain clocked in without me."
)


def excuse() -> str:
    """Return the single excuse line."""
    return FIRST_HALF + SECOND_HALF


def main() -> None:
    """Write the excuse to /output/entry.txt, with no trailing newline."""
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
