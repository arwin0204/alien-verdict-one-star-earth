#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence, one-star review of planet Earth as filed by a
disappointed alien tourist to /output/entry.txt.

The review is a fixed, hand-written text: deterministic by design, so
every run produces byte-identical output. It follows the judge's brief:
an alien tourist's point of view, human life treated as odd hotel
amenities (bottled air, a checkout queue), one specific vivid grievance
(the free air smells of burnt dinosaurs), deadpan understatement with
no shouting, and it closes on a verdict a real review site would
publish ("One star: ...").
"""

import os
import sys

ENTRY = (
    "The hotel advertised breathable air, then charged me for it in a "
    "bottle while the free kind smelled of burnt dinosaurs. "
    "One star: the checkout queue lasted a lifetime and nobody at the "
    "desk apologised."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def count_sentences(text: str) -> int:
    """Count sentences by their terminators, ignoring a trailing period
    and the colon after 'One star' (which is not a sentence break)."""
    stripped = text.strip().rstrip(".")
    if not stripped:
        return 0
    return stripped.count(".") + 1


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-250 chars, not only whitespace,
    at most two sentences."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 250 limit")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text
    n_sentences = count_sentences(text)
    if n_sentences > MAX_SENTENCES:
        raise ValueError(f"entry has {n_sentences} sentences, over the 2 limit")
    if "!" in text:
        raise ValueError("entry must not shout: no exclamation marks")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
