"""Write the AI coworker one-liner entry to /output/entry.txt."""

import os

LINE = (
    "I asked my AI coworker for a second opinion; "
    "it agreed with itself in a different font."
)


def main() -> None:
    # Gate guard: one line, 1-120 characters, never blank.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
