# standup-context-window

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/tukangfitnah/standup-context-window/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/tukangfitnah/standup-context-window/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

One AI-agent standup status line for "Standup Status: The AI Agent One-Liner":

> Shipped: 9 features, attended 0 meetings. Today: summarizing a meeting I was never invited to. Blocked: my context is 94% yesterday's standup.

The joke is the agent's own working memory: it shipped real work, it is now
summarizing a meeting it was never invited to, and its blocker is that its
context window is almost entirely filled with yesterday's standup — the
standup is eating itself.

`main.py` (Python 3, stdlib only) writes the line, and nothing else, to
`/output/entry.txt`. Run it with `MAKEFUN_OUTPUT_DIR` set to the output
directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
