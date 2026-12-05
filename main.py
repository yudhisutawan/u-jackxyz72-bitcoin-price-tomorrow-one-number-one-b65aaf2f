"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the winning one-line BTC/USD call for the Binance BTC/USDT daily
close at 00:00 UTC on 7 December 2026 to /output/entry.txt.
Stdlib only; no network access; deterministic output.

The call text is fixed at build time, anchored on verified market data
for 5 December 2026 (Finnhub/Binance, 18:46 UTC): spot ~$43,432, day
open $49,665, day low $40,833; 4 Dec low $42,000, close $45,500.
CoinDesk (5 Dec): "Traders are now watching $40,000, the round number
just below Friday's low" — Deribit holds ~3,600 BTC of bets paying off
below $40k, after ~$3.8B of liquidations in 24 hours. A weekend
liquidation flush tagging $40,000 is the single most concrete and
plausible story in the field.

Tournament winner (L1, 110 characters) over 12 candidates in
CANDIDATES.md / TOURNAMENT.md — 5-0 head-to-head in the shortlist,
20/20 on the judge criteria. Hermes top pick (Kandidat 1, $40,000)
shares the same thesis; L1 is the sharper, shorter version of it.
"""

import os

ENTRY = (
    "BTC close: $40,000. Weekend liquidation flush tags the "
    "round-number support as thin Sunday liquidity dries up."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-280 UTF-8 chars,
    # non-blank, and the entry must hold exactly one price number.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"
    assert ENTRY.count("$") == 1, "entry must name exactly one price"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
