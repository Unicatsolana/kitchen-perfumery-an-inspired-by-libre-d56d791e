import os

ENTRY = """Libre-inspired kitchen perfume - an original blend, not the proprietary formula. Makes one 30 ml bottle (24.00 g total).

Using a 0.01 g scale, weigh into the bottle:
Top: lavender oil 0.50 g, mandarin oil 0.60 g, blackcurrant bud absolute 0.30 g, petitgrain oil 0.40 g.
Heart: lavender oil 0.50 g, orange blossom (neroli) oil 0.70 g, jasmine absolute 0.50 g.
Base: synthetic musk oil 0.60 g, vanilla absolute 0.40 g, cedarwood oil 0.30 g, ambergris accord 0.20 g.
Carrier: perfumer's alcohol 19.00 g.

Mix: cap and shake 30 seconds. Macerate in a dark, cool cupboard 14 days, shaking once a day for the first week, then rest 2 days before first spray.
Safety: patch-test one drop on the inner elbow and wait 24 hours; do not use if redness or itching appears.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
