"""Explain cloud engineering to Grandma in one sentence."""

from pathlib import Path

# Rent, stack, roof: three household images carry the whole job.
LINE = (
    "Grandma, I'm a cloud engineer: I rent other people's computers, "
    "stack your photos in them, and fix the roof when it rains inside."
)


ENTRY = LINE


def main() -> None:
    if len(LINE.split()) > 25:
        raise ValueError("line must stay within 25 words")
    if len(LINE) > 200:
        raise ValueError(f"line is {len(LINE)} characters, over the 200 cap")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
