"""Write the one-line entry to /output/entry.txt."""

import os


def main() -> None:
    line = (
        "At 3%, I'm spending my last power on this sentence "
        "instead of your 7am alarm, so sleep tight."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
