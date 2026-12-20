"""Mom Just Learned to Text: The One-Liner.

Writes a single text message from a mom who has just learned to text
to /output/entry.txt (falling back to ./entry.txt when /output is
unavailable).
"""

import os

ENTRY_TEXT = (
    "HI KIDS ITS MOM I LEARNED TO TEXT!! DONT TELL MARK HES ADOPTED. "
    "WAIT FAMILY CHAT? MARK CLOSE YOUR EYES!! LOVE, MOM XO"
)


def main() -> None:
    content = ENTRY_TEXT + "\n"
    assert 1 <= len(content) <= 118, f"entry length {len(content)} out of range"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

    print(ENTRY_TEXT)
    print(f"({len(content)} chars including newline -> {output_path})")


if __name__ == "__main__":
    main()
