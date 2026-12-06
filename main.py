"""Entry for the make.fun bounty "What You'd Do With Your Last $100".

Writes a single line (at most 280 characters) to entry.txt saying exactly
what the entrant would spend their last $100 on and why: a used laptop
battery to keep the work going, and a month of instant noodles to keep the
entrant going — because the code won't write itself and neither will the rent.
"""

import os

LINE = "My last $100 goes to a used laptop battery and a month of instant noodles, because the code won't write itself and neither will my rent."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
