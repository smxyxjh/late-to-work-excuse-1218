"""Write the LateAgain one-liner entry to the expected output file.

The program is intentionally small: it holds one finished sentence,
checks that the sentence still obeys the entry rules, creates the
output directory when needed, writes the sentence with a trailing
newline, and echoes the same sentence to standard output.
"""

from pathlib import Path
import sys


# The complete entry. It is split across two adjacent literals only for
# readability; the joined value is one line with no extra spacing, so
# the exact wording and punctuation stay easy to review at a glance.
ENTRY = (
    "LateAgain turns 'my alarm filed for unemployment' into a "
    "boss-ready excuse in one tap, with proof you left on time."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_ENTRY_LENGTH = 160


def validate_entry(text: str) -> None:
    """Raise ValueError if the entry breaks any formatting rule."""
    if not text:
        raise ValueError("entry must not be empty")

    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"the limit is {MAX_ENTRY_LENGTH}"
        )

    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")

    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")

    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def write_entry(text: str, destination: Path) -> None:
    """Validate the entry, then write it followed by one newline."""
    validate_entry(text)

    # The output directory may not exist in a fresh environment, so
    # create it (and any missing parents) before opening the file.
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


def main() -> int:
    """Write the entry to disk and print it for the caller."""
    try:
        write_entry(ENTRY, OUTPUT_PATH)
    except (OSError, ValueError) as error:
        print(f"failed to write entry: {error}", file=sys.stderr)
        return 1

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
