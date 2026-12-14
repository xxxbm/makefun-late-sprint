"""Funniest one-line late excuse. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "Sorry -- I left on time, then my keys, wallet, and dignity took "
    "turns hiding from me."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
