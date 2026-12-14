"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line (a named dish plus the single trick that
makes it taste like home) to /output/entry.txt. Pure standard library,
fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Grandma's tomato-egg noodles: the trick is smoking-hot oil — "
    "eggs puff lacy-edged in seconds, tomatoes slump to sweet jam, "
    "then slurp straight from the wok, no bowl, no witnesses."
)


def main() -> None:
    # Gate check: 1-200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read back and verify the bytes on disk match exactly.
    with open("/output/entry.txt", "rb") as fh:
        assert fh.read() == (ENTRY + "\n").encode("utf-8")


if __name__ == "__main__":
    main()
