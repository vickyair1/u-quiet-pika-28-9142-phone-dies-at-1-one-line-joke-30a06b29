"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes the entry's single joke line to /output/entry.txt, the path the
bounty harness reads. The line is 99 characters, inside the 1-140
character gate.
"""

import os

LINE = (
    "Last text at 1%: 'top drawer, blue cable,' not 'I love you.' "
    "Translator deceased. Love, translated."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
