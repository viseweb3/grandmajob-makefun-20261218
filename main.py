"""Write the entry for this make.fun bounty to /output/entry.txt."""

import os

ENTRY = "Grandma, I'm a cloud engineer: I rent other people's computers, stack your photos in them, and fix the roof when it rains inside."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
