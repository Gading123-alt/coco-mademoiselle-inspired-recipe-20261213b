import os

TEXT = (
    "10 g spray, 20% strength. On a 0.01 g scale weigh: base — "
    "patchouli 0.24 g (12%), white-musk fragrance oil 0.20 g (10%), vanilla "
    "oleoresin 0.10 g (5%), vetiver 0.06 g (3%); heart — rose geranium "
    "(May-rose stand-in) 0.32 g (16%), jasmine fragrance oil 0.24 g "
    "(12%), lychee fragrance oil 0.16 g (8%); top — FCF bergamot 0.40 g "
    "(20%), sweet orange 0.28 g (14%). Concentrate = 2.00 g / 100%. Add "
    "8.00 g perfumer's alcohol (96% ethanol), cap, shake 30 s, rest "
    "14 days dark, shaking daily; chill 2 hours, coffee-filter into a 10 ml "
    "atomiser. Wears: orange sparkle 15 min, rose-jasmine with "
    "a lychee lift by 1 h, clean patchouli-musk-vanilla at 6 h. Too sharp? "
    "Rest 7 more days before touching it. Too sweet? Next batch swap 0.04 g "
    "lychee for bergamot. Patch-test; FCF bergamot avoids sun risk."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
