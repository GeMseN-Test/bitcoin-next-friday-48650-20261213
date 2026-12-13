"""Bitcoin Next Friday: one exact number, one concrete reason.

The call: ETF buyers faded on Friday after a strong inflow week,
so the Dec. 18 close stays below the $50,000 round number.
"""

import os

ENTRY = (
    "Bitcoin ends Friday, Dec. 18 at $48,650: Friday's $197M ETF "
    "outflow after a $571M inflow week shows buyers fading below $50,000."
)


def check(entry: str) -> str:
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.count("$48,650") == 1
    assert "\n" not in entry
    return entry


def main() -> None:
    entry = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
