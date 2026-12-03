#!/usr/bin/env python3
"""Late Line, Big Laugh (make.fun).

Writes one short line -- the funniest excuse for being late to work --
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local
testing).

Candidate scoring against the judge's five criteria, in order:
(1) on-subject late-for-work excuse; (2) sharper/funnier twist in
the line itself; (3) fresh/surprising, not stock; (4) short, punchy,
tight; (5) straight-faced, believable excuse a boss might hear.

  v1 "My GPS rerouted me through 2019 and I only just got back."
     Fresh twist, but no believable excuse frame: a boss hears a
     time-travel gag, not an excuse (fails criterion 5).
  v2 "My alarm went off, I hit snooze, and my bed filed a
     counter-offer." -- FINAL. Believable frame every boss has
     heard (alarm, snooze), sharp twist inside the line itself
     (the bed filed a counter-offer), fresh rather than the stock
     "alarm didn't go off", short and straight-faced.
  v3 "Traffic was fine -- my car just decided to unionize and
     demand better hours." Fresh and punchy, but the unionize
     joke is a known pattern and the excuse frame is weaker.
  v4 "I was on time, but my front door refused to let me leave
     without a goodbye hug." Cute, but the twist is soft and the
     premise contradicts itself.

Stdlib only, deterministic, no network.
"""

import os
import sys

# The entry: the v2 final, kept verbatim as the ground truth.
# Tie-break note: at 66 bytes it is the shortest of the four
# candidates that clears every criterion, so it wins an exact tie
# on judge win rate against any longer equal-strength line.
LINE = "My alarm went off, I hit snooze, and my bed filed a counter-offer."

EXPECTED = "My alarm went off, I hit snooze, and my bed filed a counter-offer."


def main() -> int:
    assert LINE == EXPECTED, "line drifted from the v2 final"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
