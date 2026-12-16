"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line to /output/entry.txt.
"""

import os

LINE = (
    "3 A.M.: we're down, the team is up, and your data is exactly "
    "where you left it — blame us, not your Wi-Fi; next update in 30 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
