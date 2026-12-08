import os

ENTRY = (
    "Bitcoin trades near $46,938 on 8 Dec 2026, inside a 24-hour range of "
    "$46,046-$48,761, still digesting the post-halving cycle (April 2024). "
    "My call is cautious: on Christmas Day, 25 Dec 2026, BTC closes at "
    "$45,000, inside a $41,000-$49,000 range, with 55% confidence. Three "
    "checkable drivers: (1) funding rates cooled from hot November levels, "
    "removing the leveraged bid; (2) funds lock in gains before 31 Dec, "
    "with year-end profit-taking hitting thin books; (3) holiday liquidity "
    "thins after 20 Dec, so small sales move price more, while spot ETF "
    "flows turned mixed. Assumes no macro shock, flat-to-negative ETF "
    "flows, and no dovish surprise. This call is wrong if weekly ETF "
    "inflows exceed $800M, BTC breaks and holds above $50,000, or the Fed "
    "delivers a clearly dovish rate cut."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
