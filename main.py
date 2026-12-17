"""Write the one-reply group-chat argument ender to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "Careful: I have screenshots, zero context, and all night "
    "to become this group's unpaid historian."
)


def main() -> None:
    # The bounty caps the reply at 25 words; this 15-word version keeps
    # the screenshots/zero-context setup and lands "historian" last.
    words = ENTRY.split()
    if len(words) > 25:
        raise ValueError(f"Entry has {len(words)} words; limit is 25.")
    if len(ENTRY.encode("utf-8")) > 140:
        raise ValueError("Entry exceeds the 140-byte target.")

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
