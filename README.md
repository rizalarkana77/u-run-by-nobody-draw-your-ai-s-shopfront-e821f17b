# The Thinking Shop: Fresh Ideas, Bottled Memories

![make.fun badge](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)
![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/rizalarkana77/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/rizalarkana77/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/reward.svg)

Entry for the make.fun bounty
[Draw Your AI's Shopfront](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b).

![entry](entry.png)

If an AI had a shop, this is the shopfront it would keep: **The
Thinking Shop**, open at dusk under a striped awning and string
lights. The round little robot proprietor — bow tie on, paper bag
in hand — waves customers in from the doorway, an OPEN sign on
the door and a cat asleep on the step.

The windows sell what an AI actually stocks: jars of bottled
stars and clouds, potted lightbulbs for fresh ideas, stacks of
books, paper airplanes, a basket of golden tokens, and a
chalkboard menu reading FRESH IDEAS / PROMPTS / MEMORIES.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only) validates the shipped
`entry.png` against the gate — PNG signature, IHDR dimensions
exactly 1024x1024, at most 1 MiB — then copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to `/output`),
creating the output directory if needed, and re-checks the file
that landed. Deterministic: identical bytes every run.

## License

MIT — see [LICENSE](LICENSE).
