#!/usr/bin/env python3
"""Check real discount percentage vs typical street price to spot inflated MSRPs."""

import argparse


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify if a sale price is a real discount.")
    parser.add_argument("--claimed-msrp", type=float, required=True, help="Crossed-out MSRP shown on store page")
    parser.add_argument("--typical-price", type=float, required=True, help="Typical average price over past 90 days")
    parser.add_argument("--sale-price", type=float, required=True, help="Current sale price")
    args = parser.parse_args()

    fake_off = (1.0 - args.sale_price / args.claimed_msrp) * 100
    real_off = (1.0 - args.sale_price / args.typical_price) * 100
    savings = args.typical_price - args.sale_price

    print(f"Advertised Discount (vs ${args.claimed_msrp:.2f} MSRP): {fake_off:.1f}% off")
    print(f"Real Discount (vs ${args.typical_price:.2f} typical):  {real_off:.1f}% off (${savings:.2f} saved)")
    if fake_off - real_off >= 10:
        print("Verdict: CAUTION — Advertised MSRP appears inflated compared to typical street price.")
    elif real_off >= 15:
        print("Verdict: SOLID DEAL — Meaningfully below typical historical price.")
    else:
        print("Verdict: MINOR DIP — Modest discount compared to typical pricing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
