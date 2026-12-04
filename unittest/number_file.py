from pathlib import Path


def load_numbers(path: Path) -> list[int]:
    """Lue UTF-8-tiedostosta yksi kokonaisluku kultakin ei-tyhjältä riviltä."""
    text = path.read_text(encoding="utf-8")
    return [int(line) for line in text.splitlines() if line.strip()]
