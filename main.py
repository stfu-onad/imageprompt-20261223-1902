"""Reusable image prompt + forced detail, written to /output/entry.txt."""

import os

TEXT = (
    "candid photo of [subject] in late window light, a chipped enamel "
    "mug in the foreground, 35mm film grain, muted colors\n"
    "a chipped enamel mug"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
