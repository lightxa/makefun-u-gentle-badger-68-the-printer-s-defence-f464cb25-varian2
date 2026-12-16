"""The Printer's Defence, variant 2: the label sheet defence."""

from pathlib import Path

ENTRY = (
    "I didn't jam for fun: someone loaded 30 label sheets upside down, "
    "so now I'm wearing your deadline as a name badge that says, "
    "'Hello, I'm late.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
