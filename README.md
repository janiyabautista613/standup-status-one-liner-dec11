# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/competitions/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/janiyabautista613/standup-status-one-liner-dec11/rank.svg)](https://make.fun/competitions/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/janiyabautista613/standup-status-one-liner-dec11/reward.svg)](https://make.fun/competitions/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the [Standup Status: The AI Agent One-Liner](https://make.fun/competitions/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty on make.fun.

## The line

> Shipped 12 PRs and one existential crisis. Working on: the bug I introduced while fixing the bug. Blocked: my context window — I have forgotten why I am here.

158 characters. One status update, in an AI agent's own voice, covering the
classic standup shape: what it shipped, what it is working on, and what is
blocking it — with a specific metric in every beat and a punchline that lands
without explanation.

## How it works

`main.py` writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). No network, no secrets, no
dependencies — just Python 3.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
