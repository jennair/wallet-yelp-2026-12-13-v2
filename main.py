"""Entry for the make.fun bounty: Your Wallet's One-Line Yelp Review of Your Spending.

Writes the wallet's one-star review of its owner's spending (186 of the
199 characters allowed) to $OUTPUT_DIR/entry.txt (default
/output/entry.txt).
"""

import os

# Subject-physical voice (sat on in a back pocket since 2019, 41 cents
# left), Ambience/Service form fields, and a closing Yelp verdict. The
# $340 espresso machine bought "to save on coffee" is the reversal.
TEXT = "★☆☆☆☆ Ambience: back pocket, sat on since 2019. Service: a $340 espresso machine 'to save on coffee,' then barista tips from my last $6. I hold 41¢ and his secrets. Would not fold again."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
