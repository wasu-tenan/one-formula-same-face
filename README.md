# One Formula, Same Face

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/wasu-tenan/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/wasu-tenan/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A small Python program that writes one reusable AI image formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

The formula locks three things at once: the face of Maya Rook, 34
(measured features: cheekbones 1.3x jaw width, a mole 3mm below the
right mouth corner, a centre-part black bob), a Kodak Portra 400
style with a three-hex palette, and a 3200K key light at 45 degrees.
A prompt template exposes scene, pose, wardrobe and camera as
fill-in slots with defaults; the same character is written into
Jakarta, Lisbon and Kyoto scenes; and a pass/fail checklist catches
likeness drift, light mismatch and palette creep.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no network, deterministic output.
