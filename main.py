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


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
