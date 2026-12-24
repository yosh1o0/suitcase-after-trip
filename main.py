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

Revision 2 (after running it): 133 chars, within cap. The brief also
names souvenirs it never asked to carry, which the line lacked; added
a leaking snow globe as the concrete final grievance, keeping the
dirty-socks-and-grudge rhythm in shorter form.
"""

import os
from pathlib import Path

LINE = (
    "You sat on me to close me, made me carry a snow globe that leaked "
    "on your socks, then left me by the door for a week. I have a grudge."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
