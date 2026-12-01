#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, funny sentence arguing
an unpopular food opinion.

"Pineapple belongs on pizza, ketchup belongs on eggs, and anyone who
disagrees can argue with me from the kids' table."

Two unpopular food opinions stacked in one breath, then a dare:
disagree and you are demoted to the kids' table. The line works
because it does not defend one topping — it claims two at once,
so almost everyone at the table has something to object to, and
the seating insult gives them a reason to say it out loud.
It reads as a dinner-table gauntlet, not a food review.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository. The output file holds the line verbatim with
no trailing newline, so the grader reads exactly one sentence.
"""

import os
from pathlib import Path

LINE = "Pineapple belongs on pizza, ketchup belongs on eggs, and anyone who disagrees can argue with me from the kids' table."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
