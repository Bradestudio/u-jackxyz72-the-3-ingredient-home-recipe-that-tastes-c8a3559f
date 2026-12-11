"""Entry for make.fun bounty u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.

One line, at most 160 characters: a 3-ingredient home recipe that tastes
expensive, naming the three ingredients and the one small trick.

Candidate diagnosis (own revisions, judged on appetite, specificity,
cookability, ordinary ingredients, fine-dining result):

- REJECTED browned-butter lemon spaghetti: craveable and technically
  clean, but the most predictable line in the field; the trick is the
  brief's own example, so it reads generic next to any specific rival.
- REJECTED charred cabbage wedges in butter with lemon: dramatic cheap-
  to-bistro transformation, but cabbage is polarising on appetite and
  butter held 6 minutes a side invites a "that burns" objection.
- REJECTED pan-fried gnocchi, brown butter, sage: a real restaurant
  classic, yet gnocchi and sage are less ordinary than the brief wants
  and the pan-fry method is debatable for store-bought gnocchi.
- REJECTED dry-seared mushrooms, butter, garlic: flawless technique,
  but it lands as a side dish, so "cook it tonight" is weaker.
- REJECTED lemon-garlic chicken thighs: strong dinner, but no salt is
  named, so a home-cook judge can fairly call the seasoning incomplete.
- CHOSEN caramelised-onion spaghetti: three dirt-cheap, ordinary
  ingredients; the trick is patience made exact (sliced, low, 40 min,
  mahogany-jammy); salted butter covers seasoning; the result borrows
  French onion soup's expensive aura while staying a glossy pasta
  anyone wants tonight. "3 onions" and "40 min" give cookable numbers,
  and "for pennies" states the cheap-to-expensive contrast outright.
"""

LINE = (
    "Spaghetti, 3 onions, salted butter: cook sliced onions low in butter "
    "40 min until mahogany-jammy; toss with hot pasta — glossy, "
    "French-onion rich for pennies."
)


def gate_check(line):
    """Mirror the house gate: 1-160 chars, one line, non-blank."""
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip() or line != line.strip():
        raise ValueError("line must be non-blank, no edge whitespace")


def main():
    import os

    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
