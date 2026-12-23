# One Image Prompt That Always Works

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/mola000011/image-prompt-20261223/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/mola000011/image-prompt-20261223/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Entry for the [One Image Prompt That Always Works](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438) bounty on make.fun — a single image prompt that works on any image: recreate it exactly, with one concrete change.

## The prompt

`main.py` (stdlib only, no network, no rendering) writes exactly two lines to `/output/entry.txt`:

> Recreate this image exactly, but add a small red paper crane on the left shoulder.
>
> A small red paper crane on the left shoulder.

One concrete detail — a small red paper crane on the left shoulder — so the prompt is specific enough to be testable on any image, and short enough to pass the sealed gate: the whole `entry.txt` is 128 characters of text plus a trailing newline (129 bytes), within the 1–140 character limit the sealed scorer checks. No generic filler words (stunning / beautiful / realistic / 8k / masterpiece).

## Reproduce

```sh
python3 main.py
cat /output/entry.txt
```

Clean test, run twice from a foreign working directory (`cd /tmp`): byte-identical output both times, sha256 `1e4b90931028e8b1957a3dc22e73748a42ff7aaef7bb0feee68d627a06181286`, 129 bytes.

## License

MIT — see [LICENSE](LICENSE).
