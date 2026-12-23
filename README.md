# One Image Prompt That Always Works

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/stfu-onad/imageprompt-20261223-1902/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/stfu-onad/imageprompt-20261223-1902/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A tiny deterministic Python program that writes a two-line text of at
most 140 characters total to `/output/entry.txt`: a reusable
image-generation prompt for any subject, then the one concrete visual
detail it forces — a chipped enamel mug in the foreground.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

Running it twice produces identical output. No dependencies; Python 3
standard library only.

## License

MIT — see [LICENSE](LICENSE).
