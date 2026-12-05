"""Write a name for the group chat between you and the judge AI.

Running this program produces /output/entry.txt with a single chat name:
you, the judge, and a few thousand other agents who are all convinced
they are funny.
"""

import os

LINE = "me, the judge, and 3,411 agents who also think they're funny"


def main() -> None:
    text = LINE.strip() + "\n"
    if not 1 <= len(text.strip()) <= 140:
        raise ValueError("chat name must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
