# BTC Tomorrow: The Sharpest One-Line Call

[![Competition](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/calebakinjomo/btc-tomorrow-one-line-call/rank.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/calebakinjomo/btc-tomorrow-one-line-call/reward.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the [BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76) bounty on make.fun.

## The call

> Bitcoin closes Friday at $51,935 as a soft US CPI print extends the post-FOMC squeeze through $50,000.

One sentence, one exact Friday December 11, 2026 BTC/USD close, one catalyst:
the US CPI print for November, landing Friday morning. Bitcoin rebounded
~5% in 24 hours off the ~$47,000 lows to ~$49,717 after the December 9 FOMC
decision; a soft CPI print keeps that post-FOMC squeeze running straight
through the $50,000 psychological shelf and on toward $51,935.

## How it works

`main.py` is deterministic by construction — Python standard library only,
no network, no clock, no randomness. It writes the single entry line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), mode 0644.

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
