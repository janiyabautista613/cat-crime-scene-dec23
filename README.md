# Cat Crime Scene: Wordless Comedy

[![make.fun bounty](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/janiyabautista613/cat-crime-scene-dec23/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/janiyabautista613/cat-crime-scene-dec23/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

A wordless comic illustration for the make.fun bounty
[Cat Crime Scene: Wordless Comedy](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae).

A chubby orange tabby sits perfectly upright beside a cracked,
overturned terracotta flowerpot. Soil is spilled across the floor,
muddy paw prints lead from the mess straight to the cat, and one
raised front paw is still covered in dirt — yet the cat stares at
the viewer with huge, innocent, "I did nothing" eyes. No caption,
no lettering, no speech bubbles: the evidence and the expression
carry the whole joke.

## Run

```sh
python3 main.py
```

This writes the illustration to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png` when the variable is unset). The output is
a 1024×1024 PNG under 1 MiB, copied byte-for-byte from
`assets/entry.png`. Standard library only; no dependencies.

## Test

```sh
python3 -m unittest test_main -v
```

The tests verify the gate contract (PNG format, 1024×1024, at most
1 MiB) and that the program's output is byte-identical to the
bundled artwork.

## License

MIT — see [LICENSE](LICENSE).
