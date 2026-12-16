"""One calm status line for a 3 A.M. outage.

The bounty asks for a single status-page line of at most 140
characters. This line owns the failure plainly ("we're down"),
shows a human response is already under way ("the team is up"),
reassures readers that their data is untouched, deflects the
usual self-blame about home Wi-Fi with a dry joke, and closes
with a concrete promise for the next update in 30 minutes.
"""

import os

MAX_LINE_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"

LINE = "3 A.M.: we're down, the team is up, and your data is exactly where you left it — blame us, not your Wi-Fi; next update in 30 minutes."


def validate_line(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the brief.

    Raises:
        ValueError: If the line is blank or longer than
            ``MAX_LINE_LENGTH`` characters.
    """
    if not line.strip():
        raise ValueError("status line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"status line is {len(line)} characters; "
            f"the limit is {MAX_LINE_LENGTH}"
        )
    line.encode("utf-8")
    return line


def main() -> None:
    """Validate the status line and write it to ``OUTPUT_PATH``."""
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
