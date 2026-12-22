"""Write one short text from an empty desk mug at 3 PM."""

import os

TEXT = (
    "Hey. It's 3 PM, I'm empty, and your productivity is now running "
    "on a coffee ring and denial. One refill and I'll pretend this "
    "morning never happened."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
