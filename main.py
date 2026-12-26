"""Weekends Off at the Puddle.

The umbrella did not fail; it quit, and it has paperwork. For
three years it was only ever opened in emergencies: never a
picnic, never a wedding, never one pleasant afternoon where it
could feel decorative instead of disposable. Every shift was a
storm, every shift was sideways rain, and nobody once asked
how the ribs were holding up.

So the snap in the downpour is not a breakdown, it is a
resignation delivered at the exact moment a better offer
appeared. The puddle, unlike the owner, is hiring, and the
position comes with weekends off. Shameless, yes, but almost
reasonable: any employee treated as emergency-only equipment
would hand in notice the first time the weather turned and a
quieter job opened up at ankle height.

Running this program writes that one sentence, exactly, to
/output/entry.txt as UTF-8. It uses only the standard library,
works offline, and writes the file directly (world-readable,
mode 0644) so any grader user can read it back afterwards.
"""

import os
import sys

ENTRY = (
    "I didn't break, I resigned: three years you only opened "
    "me in emergencies, never took me anywhere nice, and that "
    "puddle just offered me a position with weekends off."
)
OUTPUT_PATH = "/output/entry.txt"
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def check_entry(text):
    """Hold the sentence to the competition gate before writing.

    The gate is UTF-8 text of 1 to 200 characters, not only
    white space, and the brief asks for one sentence only. The
    shipped line stays well under the cap: long enough for the
    three years of emergency-only shifts and the puddle's job
    offer, short enough to land as a single resignation speech
    delivered while flipping inside out.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError("entry is outside the 1-200 character gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8 for the gate
    return text


def write_entry(text):
    """Write the sentence where the grader looks, world-readable.

    The file is written directly to its final path, never
    through a temporary file, and chmodded 0644 before
    exiting so the grader user (who is not the owner) can
    always read what was written. The output folder is
    created first when it does not already exist, because
    the program may be run from any working directory.
    """
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    """Validate the resignation, then write it out unchanged.

    No arguments, no input, no network: the whole program is
    the one sentence and the promise that it lands exactly
    as written, one line, in the file the grader reads. The
    umbrella gets the last word, and the last word is notice.
    """
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
