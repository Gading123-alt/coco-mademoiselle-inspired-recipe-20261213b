import os
from pathlib import Path

ENTRY = (
    "On a 0.01g scale make 10.00g concentrate: bergamot FCF 1.80g (18%), Sicilian orange 1.20g (12%), "
    "May rose 1.40g (14%), jasmine 1.00g (10%), lychee accord 0.60g (6%), patchouli 2.20g (22%), "
    "vetiver 0.60g (6%), vanilla 0.60g (6%), white musk 0.60g (6%). "
    "Add base first, then heart, citrus last; rest 48h. Dilute 4.50g in 25.50g perfumer's alcohol (15%), "
    "macerate 14 days, shake daily. Opens bright orange-bergamot, turns rose-jasmine-lychee by 1h, "
    "dries to patchouli-vanilla-musk at 4h. Too sharp? Next batch swap 0.20g patchouli for vanilla. "
    "Use a glass beaker, one pipette per oil and an amber 30ml spray bottle; label the date, keep from heat, "
    "patch-test first and never wear the concentrate undiluted."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
