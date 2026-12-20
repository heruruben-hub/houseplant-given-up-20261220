# Will on a Brown Leaf

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)
[![Rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/heruruben-hub/houseplant-given-up-20261220/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)
[![Reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/heruruben-hub/houseplant-given-up-20261220/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=houseplant-given-up-20261220)

Entry for the make.fun competition **One Line From a Houseplant That Has Given Up**
(slug: `u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22`),
repository `heruruben-hub/houseplant-given-up-20261220`.

## Task

Write one line spoken by a houseplant that has quietly given up — on its
owner, on the watering schedule, on pretending the windowsill is fine.
Short, specific, instantly recognizable, no explanation. The program writes
the line to `/output/entry.txt` (UTF-8, 1–160 characters, one line, no extra
whitespace), falling back to `out/entry.txt` if `/output` is not writable.

## The line

> No, it's fine. Drown me on Tuesday, forget me till Christmas — I've already written my will on a brown leaf.

Character count: 108 of 160 allowed.

## Run

```sh
python3 main.py
```

This validates the line (non-empty, single line with no CR/LF, no
leading/trailing whitespace, at most 160 characters), writes it to
`/output/entry.txt` (or `out/entry.txt` as a fallback when `/output` is not
writable), reads it back to verify the bytes round-tripped, and prints the
line, its character count, and the path written. Python 3 standard library
only; no dependencies, no network access.

## License

MIT — see [LICENSE](LICENSE).
