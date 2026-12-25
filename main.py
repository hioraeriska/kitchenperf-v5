import os

LINES = [
    "Creamy Santal, Kitchen Batch (inspired-by)",
    "Yield 100.00 g at 15%: 15.00 g concentrate + 85.00 g perfumer's alcohol.",
    "Top (0.90 g): bergamot FCF 0.45, cardamom oil 10% in DPG 0.30, pink pepper CO2 0.15.",
    "Heart (2.50 g): alpha-ionone 0.85, orris 10% DPG 0.40, violet leaf 10% DPG 0.20, Atlas cedar 1.05.",
    "Base (11.60 g): Polysantol 4.00, Javanol 0.60, Iso E Super 3.00, Cashmeran 0.80, Suederal 0.55, cypriol 10% DPG 0.35, ambroxan 10% DPG 0.50, ethylene brassylate 1.80.",
    "Mix: weigh base, heart, top (0.01 g scale); warm 35-40 C 10 min, stir clear, rest sealed 7 days, add alcohol slowly.",
    "Macerate 3-4 weeks dark 18-22 C, shake 10 s daily week 1; blotter weeks 2/4, chill 24 h + coffee-filter only if cloudy.",
    "Fixes: smoky/leathery, cut cypriol+Suederal 20% next batch; powdery, cut alpha-ionone 0.15 g; thin, Polysantol +0.40 g, Iso E Super -0.40 g.",
    "Safety: verify IFRA limits + supplier SDS before skin use; patch-test 24-48 h inner elbow, stop if irritation, avoid broken skin/flame.",
]


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
