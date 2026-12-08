import os


ENTRY = (
    "Bitcoin trades $46,938 on 8 Dec 2026, inside its $46,046-$48,761 24h range, "
    "17 days before Christmas. Three drivers point moderately higher. "
    "(1) Spot ETF flows: inflows resumed after November outflows (Farside daily); "
    "sustained +$200M/day prints confirm demand. "
    "(2) Post-halving supply: the April 2024 halving cut issuance to 450 BTC/day - only ~$21M "
    "at current price, one strong ETF day absorbs it - while exchange balances keep falling. "
    "(3) Macro: perpetual funding is neutral, no crowded longs, and year-end seasonality and a "
    "softer dollar support risk assets. "
    "Christmas Day call: $52,000 (+10.8%), range $48,000-$56,000, confidence 60%. "
    "Assumes net-positive ETF flows, no Fed surprise before 25 Dec. "
    "Wrong if: spot ETFs see >$500M/day outflows for 3 straight days, or BTC closes below $44,000."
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
