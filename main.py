"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (<=160 chars) to /output/entry.txt: a single exact BTC
USD price for Friday 18 Dec 2026 plus the one concrete reason behind it.

Reasoning behind the call (13 Dec 2026): BTC bounced from about $45,600
to roughly $47,800, trying to end a nine-week losing streak. US spot
BTC ETFs took in about $571M net over the week despite a $197M Friday
outflow, the first positive week after six weeks of outflows. That
returning ETF bid meets thin pre-holiday spot supply, which supports a
grind higher into Friday rather than a fresh leg down.
"""

import os

LINE = (
    "BTC closes Friday, Dec 18 at $49,850: spot ETFs just had their first "
    "inflow week in seven (+$571M), and that bid meets thin pre-holiday supply."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
