"""Write the entry line for make.fun's "The Moon Finally Answers Back" bounty.

One line, 1 to 240 characters, in the voice of the Moon replying at last
to the wishes, howls and late-night promises of everyone staring up at
it. The program writes the line to entry.txt under the output directory
and nothing else, so two runs leave byte-identical files. It uses only
the standard library and never touches the network.
"""

import os
import sys
from pathlib import Path

LINE = "You wished on me at 2:47 a.m. for the third time this week. I heard you \u2014 but I'm 384,400 kilometres away, and I am not your therapist."

# Why this line: it follows the winner pattern from the office-jokes and
# one-star-review bounties — a real micro-scene first (a 2:47 a.m. wish,
# the third this week), a hyper-specific number (384,400 kilometres,
# the real Earth-Moon distance), then a twist that ends on a concrete
# image: the Moon refusing the job of therapist.

MIN_CHARS = 1
MAX_CHARS = 240


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        sys.exit("line must be 1 to 240 characters")
    if LINE.strip() == "":
        sys.exit("entry must not be only white space")
    if "\n" in LINE:
        sys.exit("entry must be exactly one line")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would raise PermissionError and fail the run.
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters, one line)")
