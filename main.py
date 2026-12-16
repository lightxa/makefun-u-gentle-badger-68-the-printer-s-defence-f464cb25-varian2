"""The Printer's Defence: one first-person excuse, written to the output file."""

from pathlib import Path

FRAGMENTS = (
    "I printed 312 birthday cards, 96 boarding passes and a 40-page",
    "report nobody opened. Five minutes to the deadline you asked",
    "for a page that mattered, so I panicked, jammed, and kept it.",
)


def compose() -> str:
    line = " ".join(FRAGMENTS)
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1..200")
    return line


def destination() -> Path:
    graded = Path("/output/entry.txt")
    try:
        graded.parent.mkdir(parents=True, exist_ok=True)
        return graded
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main() -> None:
    text = compose()
    destination().write_text(text, encoding="utf-8")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
