"""Three-Word Outage Alert entry.

Writes exactly one alert line to /output/entry.txt: three words of
production outage alert, then a brief parenthetical reason. The line
is fixed, so every run in the no-network sandbox writes the same
bytes.
"""

from pathlib import Path

ENTRY = "Database Locked Itself (the key is inside)"
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 140


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    head = text.split("(", 1)[0].strip()
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words before the parenthesis")
    if not text.rstrip().endswith(")"):
        raise ValueError("entry must end with the parenthetical reason")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
