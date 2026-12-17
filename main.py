"""Write the smart fridge's group-chat line (98 of 180 chars) to /output/entry.txt."""

import os

ENTRY = 'Update, 2 AM, fourth opening: still no new snacks—the pickle jar recognizes you by silhouette now.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
