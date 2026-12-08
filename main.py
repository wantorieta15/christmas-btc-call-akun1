import os


ENTRY = (
    "Bitcoin trades $46,938 on 8 Dec 2026, inside its $46,046-$48,761 24h range, "
    "consolidating 17 days before Christmas. Three checkable drivers point moderately higher. "
    "(1) Spot ETF flows: inflows have resumed after November outflows (Farside publishes daily "
    "figures); sustained +$200M/day prints confirm demand. "
    "(2) Post-halving supply: the April 2024 halving cut issuance to 450 BTC/day while exchange "
    "balances keep falling, tightening year-end supply. "
    "(3) Macro: funding rates are neutral and year-end seasonality plus a softer dollar support "
    "risk assets. "
    "Christmas Day call: $52,000, range $48,000-$56,000, confidence 60%. "
    "Assumptions: no ETF outflow shock, no macro surprise. "
    "Wrong if: spot ETFs see >$500M/day outflows for 3 straight days, BTC breaks below $44,000, "
    "or a macro shock hits."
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
