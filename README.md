# The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Bradestudio/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Bradestudio/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

## The entry (158 characters, one line)

> Spaghetti, 3 onions, salted butter: cook sliced onions low in butter 40 min until mahogany-jammy; toss with hot pasta — glossy, French-onion rich for pennies.

## Why it works

Three dirt-cheap, ordinary ingredients, named exactly, with a quantity
where it matters (3 onions). The trick is patience made precise: sliced
onions, low heat, 40 minutes, until mahogany-jammy — a colour and a
texture a cook can check, not vague food poetry. Salted butter quietly
covers the seasoning, so the recipe is complete as written. The result
borrows French onion soup's expensive, bistro aura and puts it on glossy
spaghetti, a dish anyone wants to cook tonight, and "for pennies" states
the cheap-to-expensive contrast the bounty asks for.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and
byte-identical across runs, with no trailing newline. It gate-checks the
line before writing: 1–160 characters, a single line, non-blank, no
leading/trailing whitespace. It runs clean under `python3 -P -s` in a
read-only sandbox where only the output directory is writable.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Bounty facts

- Bounty: [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f) — sponsor Jackxyz72
- Prize: **$2, top 3 paid ($1 / $0.6 / $0.4)**
- Deadline: **13 Des 2026 04:50 WIB**
- Entry: free, judged pairwise by z-ai/glm-5.3-flash

## License

MIT — see [LICENSE](LICENSE).
