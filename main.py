"""One original excuse, in the alarm clock's own voice."""

from pathlib import Path

LINE = (
    "I did ring at seven; you promoted Snooze to manager, and he has "
    "quietly approved your lateness in nine-minute increments ever since."
)
MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
