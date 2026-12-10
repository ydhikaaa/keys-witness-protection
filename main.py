"""Write the entry: one error message for an everyday human problem."""

import os

ENTRY = (
    "Error 0x80070002: 'House keys' cannot be found; they were in your "
    "hand thirty seconds ago and have entered witness protection."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1  # one sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
