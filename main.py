"""Write Grandma's funniest one-liner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sweetie, I accidentally put your photo on my dating app, "
    "3 grandpas want ME. Come Sunday, bring cake. Love Nana xx"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
