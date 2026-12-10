"""Write a short letter of encouragement after a friend's first crypto mistake."""

import os
from pathlib import Path


LETTER = """Hey,

I know that sick feeling — you bought at the top because everyone was shouting, then watched it fall and kept refreshing the price like it might change its mind. I've done the exact same thing. I sold at the bottom once and told myself I was just unlucky.

Here's the one thing I wish someone had told me that night: the loss is tuition, not a verdict on you. The market doesn't know your name, and it doesn't get to decide whether you're smart. Next time, decide what you'd pay before the crowd starts shouting, and write it down.

You're not out. You're just early in learning. Keep the receipt, keep going.

— Your friend who learned the same way"""


def main():
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
