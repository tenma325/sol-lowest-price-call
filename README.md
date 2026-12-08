# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tenma325/sol-lowest-price-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tenma325/sol-lowest-price-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

This repository holds my entry for the make.fun bounty [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The call commits to one exact low, $57.23, instead of a range. The reasoning is mechanical rather than sentimental: the $58.68 shelf that held the recent low is cracking under the slide from the $62.13 rejection, and the stop orders parked below the round $58 level are forced sellers whose sweep should carry the price to the printed low.

**Entry:** SOL 24h low $57.23 — the $58.68 shelf cracks under the slide from $62.13, and stop orders below $58 finish the sweep.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt` and prints the same line to standard output. Before writing, it checks that the dollar figures are ordered low–shelf–rejection, that the exact predicted low appears exactly once with no hedge words, that the reason names the stop-sweep mechanism, and that the line stays within the 1–180 character gate.

## License

MIT — see `LICENSE`.
