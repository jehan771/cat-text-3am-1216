"""Write the funniest one-line text a cat would send at 3 A.M."""

import os

ENTRY = "threw up on your rug. considered your bed. chose mercy."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
