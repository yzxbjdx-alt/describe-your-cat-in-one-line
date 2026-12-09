#!/usr/bin/env python3
"""Describe Your Cat in One Line - a make.fun entry.

Prints exactly one line (at most 200 characters) that carries the
whole cat: the 3 a.m. ritual, the running body count of glasses,
and who ends up holding the broom for a crime he did not commit.
"""

SCENE = (
    "At 3 a.m. on the dot my cat tips the nightstand glass over the edge, "
    "then watches me sweep up like I dropped it."
)
TALLY = "Eight glasses this year."
VERDICT = "His record: spotless. Mine: sweeping."


def describe_cat() -> str:
    """Assemble the single line: scene, tally, verdict."""
    return f"{SCENE} {TALLY} {VERDICT}"


def main() -> None:
    line = describe_cat()
    if len(line) > 200:
        raise SystemExit(f"line too long: {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()
