"""Write the one-line Bitcoin prediction entry to entry.txt."""

from pathlib import Path

ENTRY = (
    "$49,486 — with fear at 7/100 after a brutal year, short covering drags "
    "Bitcoin toward the $50,000 wall by Friday, close enough to hurt, not through it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
