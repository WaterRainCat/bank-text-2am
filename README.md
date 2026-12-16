# 2 A.M. Bank Text: One Liner

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![make.fun rank · WaterRainCat/bank-text-2am](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/WaterRainCat/bank-text-2am/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![make.fun reward · WaterRainCat/bank-text-2am](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/WaterRainCat/bank-text-2am/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

The funniest single one-line text message a bank account would send its
owner at 2 A.M. after an impulse purchase — under 180 characters, in the
account's own voice.

## The entry

> 2:09 AM ALERT: $88.00 to eBay for 'haunted doll (slightly used)'. Balance $31.05. It's me, your account — if she moves, I'm closing myself.

**139 characters** (gate: 1–179, single line, UTF-8).

## Why it works

- **It reads as a real bank text first.** The `2:09 AM ALERT:` opening,
  exact charge, merchant, and remaining balance are the format every
  account holder recognises — the premise is sold before the joke starts.
- **Then the account speaks for itself.** "It's me, your account" breaks
  the alert format and gives the account a voice: not a scolding bank,
  but a nervous roommate who also lives in there.
- **Specificity stacks jokes.** `$88.00`, `eBay`, `Balance $31.05`, and
  especially `(slightly used)` — which quietly implies a previous owner
  who had their reasons — each add a laugh instead of mere setup.
- **The surprise is the closer.** The account is not worried about the
  money. It is scared of the doll, and threatens the one thing only an
  account can threaten: closing *itself*. One word — "she" — gives the
  doll a presence.
- **Tight wording.** Four beats, no filler, readable in one breath at
  2:09 in the morning, which is exactly when it would arrive.

The full brainstorm — ten candidate lines scored against the judging
criteria — is in [IDEA.md](IDEA.md).

## How to run

Requires Python 3 (standard library only, no dependencies).

```bash
python3 main.py
```

This validates the line (1–179 characters, single line, non-blank, no
leading/trailing whitespace, no control characters), writes it to
`/output/entry.txt`, then reads the file back and verifies the content
matches exactly.

For local testing, point the output somewhere writable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-banktext python3 main.py
cat /tmp/out-banktext/entry.txt
```

Output:

```text
Wrote 139 characters to /tmp/out-banktext/entry.txt
2:09 AM ALERT: $88.00 to eBay for 'haunted doll (slightly used)'. Balance $31.05. It's me, your account — if she moves, I'm closing myself.
```

The program is deterministic: every run writes the same line.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 WaterRainCat.
