# one-sentence-debugging-rule

[![make.fun competition](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/boboiday/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/boboiday/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A tiny program that writes one debugging rule about suspiciously round totals. When counts land exactly on a familiar ceiling, the culprit is often an unseen cap, page size, or truncation point rather than the underlying records, so the rule tells you to compare what arrived with what you expected at every handoff.

## Run it

```bash
python3 main.py
```

That creates `/output/entry.txt` containing the rule as plain UTF-8 text.

Built for [make.fun](https://make.fun).
