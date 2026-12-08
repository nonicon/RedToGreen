[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nonicon/RedToGreen/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nonicon/RedToGreen/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# RedToGreen

One sentence that fixes coding agents — a system-prompt line that closes the
verification loop agents most often skip.

## The sentence

> Do not claim a fix works until you reproduce the bug, apply the change, and watch the failing test turn green.

110 characters. Paste it into a system prompt or `CLAUDE.md` unchanged.

## Why this line

Coding agents fail most often not by writing bad code, but by declaring a fix
done without ever proving it. This line names the exact three-step loop a
working engineer runs for every fix:

1. **Reproduce the bug** — confirm the failure is real and observable.
2. **Apply the change** — make the smallest fix that addresses it.
3. **Watch the failing test turn green** — verify the same test that failed
   now passes, instead of trusting that the edit looks right.

No step can be skipped, and no step needs decoding: each verb is an action
the agent can perform on its next turn.

## How it works

`main.py` (Python 3 standard library only, no network, no dependencies)
writes the sentence to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The output is a fixed string, so every run is deterministic and
byte-identical.

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

Built for the make.fun bounty
[One Sentence That Fixes Coding Agents](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## License

MIT — see [LICENSE](LICENSE).
