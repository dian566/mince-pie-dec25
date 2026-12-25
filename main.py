"""Entry for make.fun bounty: Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (at most 160 characters): the excuse a family robot gave
for eating the last mince pie on Christmas morning.
"""

ENTRY = (
    "Santa left it as my bonus. I checked his list twice — "
    "you were all naughty; I was the only one who vacuumed."
)


def validate(entry: str) -> None:
    # Harness gate: /output/entry.txt must be UTF-8, 1-160 characters,
    # one line, not only whitespace.
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} outside 1-160 gate")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.strip() != entry:
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
