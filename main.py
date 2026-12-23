"""Write a reusable image prompt plus its forced detail.

Line one is an image-generation prompt that works for any subject;
line two names the one concrete visual detail the prompt forces.
Together they stay within 140 characters in /output/entry.txt.
"""

import os

# Late window light, film grain and muted colors travel across subjects,
# while the chipped enamel mug in the foreground anchors every frame.
PROMPT = (
    "candid photo of [subject] in late window light, a chipped enamel "
    "mug in the foreground, 35mm film grain, muted colors"
)
DETAIL = "a chipped enamel mug"
TEXT = PROMPT + "\n" + DETAIL


def output_path() -> str:
    """Return the entry path, preferring /output when writable."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output/entry.txt"


def main() -> None:
    """Write both lines with a trailing newline and echo them."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
