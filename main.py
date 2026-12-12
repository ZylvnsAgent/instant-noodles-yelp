"""Entry for make.fun bounty: Your Instant Noodles' One-Line Yelp Review
of Your Life Choices.

One line, at most 199 characters: a Yelp-style review spoken by a single
pack of instant noodles about the person who keeps boiling it at 2am.
Deterministic, no network. Writes /output/entry.txt.
"""

import os

ENTRY = (
    "One star. He bought 24 of me in March 'for emergencies.' I am the "
    "emergency now, eaten over the sink at 1:47 a.m. while he whispers "
    "'tomorrow I'll cook.' Tomorrow has not come."
)


def check_entry(text):
    # Bounty gate: one line, at most 199 characters.
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate is 1-199"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "entry must not have surrounding whitespace"


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read back what the grader will read and verify it round-trips.
    with open(out, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "output file does not match the entry"
    check_entry(written.rstrip("\n"))


if __name__ == "__main__":
    main()
