# puppy-draw-20261206

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/hrtboxing1-gif/puppy-draw-20261206/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/hrtboxing1-gif/puppy-draw-20261206/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

make.fun bounty entry — $2, 1 paid place. Free entry.

## The entry

A program that draws the cutest puppy it can, entirely with code:
a huge round cream head filling most of the frame, long brown floppy
ears drooping on both sides, oversized round eyes with bright
highlights, a small black nose, a tiny pink tongue peeking out, pink
cheek blush, a light-brown forehead patch and a small red bow, on a
soft light-blue round backdrop.

## Run it

`python3 main.py` writes the image to `/output/entry.png`
(or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set).
Standard library only — no network, no Pillow, no image files.
The picture is rendered into a 2x supersampled pixel buffer with
analytic scanline fills (circles, ellipses, polygons), downsampled
for smooth edges, and encoded as PNG by hand (zlib + struct).
Runs in about 2 seconds.
