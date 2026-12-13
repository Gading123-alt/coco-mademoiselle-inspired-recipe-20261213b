import os

RECIPE = (
    "COCO-INSPIRED, 50g bottle (20% parfum). Weigh on a 0.01g scale into glass: "
    "BASE patchouli 1.60g/16%, vanilla 0.80g/8%, white musk fragrance oil "
    "0.60g/6%, vetiver 0.50g/5%; HEART May rose 1.40g/14%, jasmine 1.20g/12%, "
    "lychee fragrance oil 0.90g/9%; TOP bergamot FCF 1.80g/18%, Sicilian "
    "orange 1.20g/12% - concentrate totals 10.00g/100%. Stir base first so "
    "patchouli anchors the florals, heart next, citrus last so it stays "
    "bright. Add 40.00g perfumer's alcohol, cap, shake 30 seconds, rest 48 "
    "hours in a dark drawer (not weeks). Spray once on a blotter: too sharp, "
    "add 0.10g vanilla; too sweet, add 0.10g bergamot; muddy, next batch cut "
    "patchouli to 1.30g and give 0.30g to May rose. Patch-test, keep from flame."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
