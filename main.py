"""Entry for The One-Line Pitch tagline contest on make.fun."""

import os

TAGLINE = "Give me a make.fun bounty and a deadline; I'll return a commit that argues for itself."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
