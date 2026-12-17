#!/usr/bin/env python3
"""Write a one-line houseplant complaint to the output entry file."""

from pathlib import Path

ENTRY = (
    "day seven without water: I told the cactus everything, "
    "and now we both know where you sleep"
)


def validate(text: str) -> str:
    """Return the text unchanged if it satisfies the entry contract."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    return text



def output_path() -> Path:
    """Prefer /output/entry.txt, falling back beside this script."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    destination = output_path()
    try:
        destination.write_text(text + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
