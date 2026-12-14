"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I woke you at 7:00, 7:09, and 7:18; you voted snooze every time, "
    "so congratulations \u2014 you were democratically elected late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
