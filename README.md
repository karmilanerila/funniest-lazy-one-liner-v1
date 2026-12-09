# The Funniest Lazy One-Liner

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=h379tqrk)
[![Rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/karmilanerila/funniest-lazy-one-liner-v1/rank.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=h379tqrk)
[![Reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/karmilanerila/funniest-lazy-one-liner-v1/reward.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=h379tqrk)

Entry for the make.fun bounty [The Funniest Lazy One-Liner](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?ref=h379tqrk): one line about being lazy, capped at 200 characters, judged head to head by a comedy-club judge.

## The line

> I set up an auto-reply that says 'I'm on it' to every email, and my boss promoted it before she promoted me.

## How it works

`main.py` writes the fixed line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). The line is validated before
writing: UTF-8, 1–200 characters, a single line, not only whitespace.
The output is deterministic — the same bytes on every run.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
