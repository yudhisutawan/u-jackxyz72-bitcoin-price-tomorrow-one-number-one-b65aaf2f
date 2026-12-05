# Bitcoin Price Tomorrow: One Number, One Reason

[![Competition](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/yudhisutawan/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/yudhisutawan/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

Entry make.fun — one exact Bitcoin price call for the Binance BTC/USDT
daily close at 00:00 UTC on 7 December 2026, plus one sentence of
reasoning. Prize: $2 (1st $1, 2nd $0.60, 3rd $0.40).

## Entry (tournament winner L1, see CANDIDATES.md / TOURNAMENT.md)

> BTC close: $40,000. Weekend liquidation flush tags the round-number support as thin Sunday liquidity dries up.

110 characters, 1 sentence of reasoning, exactly one price number.
Anchored on verified market data 5 Dec 2026 (Finnhub/Binance, 18:46
UTC): spot ~$43,432, day low $40,833, 4 Dec low $42,000 / close
$45,500; CoinDesk: "Traders are now watching $40,000, the round number
just below Friday's low" (Deribit ~3,600 BTC bets pay off below $40k),
after ~$3.8B liquidations in 24 hours.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes the entry text
to `/output/entry.txt`:

```sh
python3 -S -P main.py
```

## Files

- `main.py` — entrypoint; writes the fixed winning call to entry.txt
- `CANDIDATES.md` — 4 local candidates + judge-criteria scores vs Hermes' 8
- `CANDIDATES-HERMES.md` — 8 Hermes candidates (top pick: $40,000)
- `TOURNAMENT.md` — pairwise head-to-head results (winner L1, 5-0)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file
