"""Write the one-line late excuse entry to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late — I rehearsed this excuse in the mirror so long that I ended up needing it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
