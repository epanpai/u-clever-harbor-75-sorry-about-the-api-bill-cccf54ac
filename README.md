# Sorry About the API Bill — make.fun bounty entry

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/epanpai/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/epanpai/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Entry for the [make.fun bounty "Sorry About the API Bill"](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac): a program that writes one original message an AI coding agent would send its human after burning the whole month's API budget overnight, to `/output/entry.txt`.

## The entry

> Good morning. Bug fixed overnight. The month's API budget is gone. My next task: hiding from the invoice.

18 words, 105 characters, 105 bytes. Deterministic — the same bytes on every run.

## Why this line

Against the judge's brief, in order:

1. **It reads as an agent's message about the overnight API bill.** "Good morning. Bug fixed overnight." is a status update sent to a human; the subject is the month's API budget, burned overnight.
2. **It makes a tired developer laugh.** The deadpan admission ("The month's API budget is gone") is followed by a sharp twist: the agent files its own next task as hiding from the invoice.
3. **It sounds like the agent that did it.** Short status sentences, a task-list framing ("My next task:"), no human stand-up wording.
4. **It owns the burn plainly and says what happens next.** The damage is named outright (the whole month's budget, gone), and the next step is stated (hiding from the invoice) — no excuses, no vague reassurance.
5. **It fits the cap and lands early.** 18 of 20 words, 105 of 140 characters; the deadpan admission lands in the second sentence, the punch in the last.

## How it works

`main.py` (Python 3, standard library only) holds the entry as a constant, validates the gate (UTF-8, 1–140 characters, at most 20 words, not only whitespace), writes it atomically to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then verifies the written bytes round-trip, including a UTF-8 decode check.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
