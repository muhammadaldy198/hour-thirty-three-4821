"""Hour Thirty-Three: Santal 33-inspired beginner perfume recipe.

Wear-result mechanism: eight-hour dry wood result first line,
0.01g scale, potency note on the smallest accord, iris and
leather raised so the heart reads sandalwood-iris-leather.
Writes the entry text to /output/entry.txt.
"""
import os

TEXT = (
    "Hour Thirty-Three: two sprays, dry saddle wood still there at hour 8.\n"
    "Santal 33 for beginners, 100g batch, cosmetic accords only,\n"
    "within supplier/IFRA limits. Weigh on a 0.01g scale, tare often.\n"
    "BASE 13.0g: Australian sandalwood 6.4g, cedarwood 3.2g,\n"
    "leather accord 2.7g, papyrus accord 0.7g. Swirl 30 seconds.\n"
    "HEART 17.4g: iris accord 2.4g, ambrox accord 1.4g, violet 0.6g\n"
    "(violet is potent; never round it up). Swirl.\n"
    "TOP 18.1g: cardamom oil 0.7g. Swirl, add perfumer's alcohol\n"
    "81.9g, cap, shake 1 minute: 100.0g, oils 18.1%.\n"
    "Macerate sealed cool/dark 4 weeks; shake daily week 1, then\n"
    "twice weekly. Strip day 14/28: cool cardamom first, then dry\n"
    "sandalwood, papery iris, worn leather; no sugar, no pickle.\n"
    "Harsh or cloudy: rest 7 days, chill 48h, coffee-filter.\n"
    "Supplier limit lower? Cut that accord, add alcohol instead;\n"
    "total stays 100.0g. WARNING patch test: one drop inner elbow,\n"
    "wait 24 hours before wider use; stop if red or itchy.\n"
    "Keep from eyes, flame, children. Never undiluted on skin."
)

AMOUNTS = {
    "sandalwood": 6.4,
    "cedar": 3.2,
    "leather": 2.7,
    "papyrus": 0.7,
    "iris": 2.4,
    "ambrox": 1.4,
    "violet": 0.6,
    "cardamom": 0.7,
    "alcohol": 81.9,
}


def main() -> None:
    oils = sum(v for k, v in AMOUNTS.items() if k != "alcohol")
    assert round(sum(AMOUNTS.values()), 1) == 100.0
    assert round(oils, 1) == 18.1
    assert AMOUNTS["sandalwood"] == max(
        v for k, v in AMOUNTS.items() if k != "alcohol"
    )
    assert AMOUNTS["iris"] + AMOUNTS["leather"] > 5.0
    assert 0.02 <= AMOUNTS["cardamom"] / oils <= 0.05
    for note in AMOUNTS:
        if note != "alcohol":
            assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
