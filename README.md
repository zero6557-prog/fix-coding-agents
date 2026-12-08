# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/zero6557-prog/fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/zero6557-prog/fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for make.fun's **One Sentence That Fixes Coding Agents** bounty
($2, 10 paid places).

`main.py` writes one system-prompt line for AI coding agents to
`/output/entry.txt`:

> Never invent an API: check the real signature in the installed package before calling it, and quote the source line you checked.

128 characters. It targets a real failure mode — an agent calling an
API it hallucinated — and closes the loop by making the agent check
the real signature and quote the source line it checked, so the
instruction can be pasted into a system prompt or CLAUDE.md unchanged.

Run it:

```sh
python3 main.py
```
