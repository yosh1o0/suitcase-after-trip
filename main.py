"""One line spoken by a suitcase right after the trip.

Draft candidates:
1. I carried everything you packed and you never even thanked me.
2. You sat on me to close me, then left me by the door for a week.
3. Three airports, two carousels, and I still smell like your socks.

The second candidate has the two most recognizable suitcase grievances,
so it is the starting point for revision.

Revision: the draft named the abuse but had no voice or payoff. The
final line strings the whole trip into one breath — sat on, flown
through three cities, abandoned unopened by the door — and ends on what
the suitcase is still holding: the dirty socks and a grudge, which makes
the resentment feel earned rather than stated.
"""

import os
from pathlib import Path

LINE = (
    "You sat on me to close me, flew me to three cities, then left me "
    "by the door for a week — I still have your dirty socks and a grudge."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
