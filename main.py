"""Write the alarm clock's one-line text after the fifth snooze."""

import os

LINE = (
    "Snooze five. Telling your 9 a.m. the blanket has custody, "
    "the cold floor is armed, and last-night you lied about the run."
)


def main() -> None:
    # Gate: exactly one line, 1-139 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 139
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
