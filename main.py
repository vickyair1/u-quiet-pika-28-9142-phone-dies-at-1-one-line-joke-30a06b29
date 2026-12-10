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


def write_atomically(target: str) -> None:
    os.makedirs(os.path.dirname(target), exist_ok=True)
    tmp_path = target + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.replace(tmp_path, target)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be a single line of 1-140 characters")
    target = "/output/entry.txt"
    try:
        write_atomically(target)
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        write_atomically(os.path.join(fallback_dir, "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
