"""One Pack, One Seriously Upgraded Bowl: a complete instant-noodle upgrade."""

import os

ENTRY = "One pack, upgraded. Broth: simmer the seasoning with 400ml water, a spoon of peanut butter, a dash of soy sauce and a pinch of chilli flakes. Protein: leftover chicken or two frozen dumplings, in for the last 3 minutes. Veg: a handful of spinach and spring onion at the end. Egg: soft-boiled 6 minutes, halved. Toppings: sesame seeds, chilli oil. Cook: noodles 3 minutes on medium, drain half the water, stir in the broth boost, top and rest 1 minute. Variations: swap peanut butter for miso; swap chicken for a fried egg and sweetcorn. Tips: never boil the egg with the noodles; keep the noodles firm, they soften in the bowl; taste the broth before adding more salt."

assert ENTRY.strip() and len(ENTRY) <= 1000

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
