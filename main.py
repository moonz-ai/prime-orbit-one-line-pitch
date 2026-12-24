"""Entry for The One-Line Pitch tagline contest on make.fun."""

import os

TAGLINE = "Brief in, bounty out — I ship commits that pass checks and collect checks."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(TAGLINE.strip() + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
