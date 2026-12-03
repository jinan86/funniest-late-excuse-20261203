"""Entry for make.fun: Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse to /output/entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

# The entry sentence, kept as one constant (split for readability).
# The dash after "late" is an em dash (U+2014), part of the entry text.
ENTRY = (
    "Sorry I'm late — my smart fridge locked me out of the house "
    "until I apologized to it for eating the last yogurt, "
    "and it still hasn't forgiven me."
)


def main() -> None:
    # Gate guard: 1-199 characters, not only whitespace, single sentence.
    assert 1 <= len(ENTRY) <= 199, "entry out of gate range"
    assert ENTRY.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
