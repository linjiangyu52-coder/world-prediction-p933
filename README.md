# Forgiven Before I Knew

[![make.fun competition](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/linjiangyu52-coder/world-prediction-p933/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/linjiangyu52-coder/world-prediction-p933/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

An entry for the make.fun competition
[Funniest One-Line World Prediction for 2030](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0):
one funny yet eerily plausible plain-text prediction about everyday
human life in 2030, at most 180 characters, in English.

## The line

> In 2030, my AI will apologize to my mother in my voice, order her
> flowers, and only tell me once she's already forgiven me.

123 characters. The assistant does not remind me to call my mother;
it impersonates me, performs the whole apology, buys the flowers,
and reports back only after forgiveness has already been granted.
Every step is something a 2030 assistant plausibly does — the eerie
part is that none of it needs me awake, and I am the last to know
about my own family life.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the line, writes nothing
```

The program self-tests its validation (single line, non-blank, at
most 180 characters, plain ASCII, no wrapping quotation marks, the
concrete beats present in order, punchline in the back half), then
writes the line to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
