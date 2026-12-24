"""Check the two planning examples using exact fractions. No dependencies or network."""

from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction
from math import ceil
from typing import NamedTuple


class Plan(NamedTuple):
    shortfall: Fraction
    loads: int
    green_loaded: Fraction
    surplus: Fraction


def plan(ordered, ready, full_load, loss_percent):
    """Order and stock are net roasted weights. A full load is green. Use 15 for 15% loss."""
    order, stock, green, loss = (Fraction(str(x)) for x in
                                  (ordered, ready, full_load, loss_percent))
    if min(order, stock) < 0 or green <= 0 or not 0 <= loss < 100:
        raise ValueError("Weights must be non-negative, load positive and loss in [0, 100).")
    need = max(Fraction(0), order - stock)
    per_load = green * (1 - loss / 100)
    count = ceil(need / per_load)
    return Plan(need, count, green * count, per_load * count - need)


def verify():
    # Each tuple is (ordered roast, unused ready stock, green per full load, loss %),
    # followed by (roast shortfall, batch count, total green used, extra NEW roast).
    checks = [
        ("12 oz and 5 lb, before", (12 * Fraction(12, 16) + 2 * 5, 2, 10, 15),
         (17, 2, 20, 0)),
        ("12 oz and 5 lb, late bag", (24, 2, 10, 15), (22, 3, 30, Fraction(7, 2))),
        ("250 g and 1 kg, before", (4 * 250 + 3 * 1000, 600, 2000, 15),
         (3400, 2, 4000, 0)),
        ("250 g and 1 kg, late bag", (5000, 600, 2000, 15), (4400, 3, 6000, 700)),
        ("100 g already promised", (4000, 500, 2000, 15), (3500, 3, 6000, 1600)),
        ("16 percent loss", (19, 2, 10, 16), (17, 3, 30, Fraction(41, 5))),
        ("more ready stock than needed", (19, 30, 10, 15), (0, 0, 0, 0)),
    ]
    for name, inputs, expected in checks:
        actual = plan(*inputs)
        if actual != expected:
            raise RuntimeError(f"{name}: got {actual}, expected {expected}")
        print(f"OK   {name}")


def weight(s):
    try:
        if len(s) > 15 or s.count(".") > 1 or not s.replace(".", "", 1).isdigit():
            raise ValueError
        return Fraction(s)
    except (ValueError, ZeroDivisionError):
        raise ArgumentTypeError("Use a non-negative decimal number, e.g. 0.6.") from None


def number(x):
    # Only round for printing. Small non-zero remainders must remain visible.
    return format(float(x), ".10g")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("values", nargs="*", type=weight, metavar="NUMBER",
                        help="Optional: net roasted order, ready roast, green load, loss percent, extra roast ordered.")
    args = parser.parse_args()
    if not args.values:
        verify()
        return
    if len(args.values) != 5:
        parser.error("Use five numbers: ordered ready green_per_load loss_percent late_order")
    order, stock, green, loss, late = args.values
    if not 0 <= loss < 100 or green <= 0:
        parser.error("Loss must be below 100 and full load must be positive.")
    print("Use net roasted weights for orders and ready stock. A full load is green. Use one weight unit. Loss is a percent.")
    for label, amount in (("Before", order), ("After", order + late)):
        p = plan(amount, stock, green, loss)
        print(f"{label:6}  roast needed {number(p.shortfall)}, full batches {p.loads}, "
              f"green to load {number(p.green_loaded)}, extra roast {number(p.surplus)}")


if __name__ == "__main__":
    main()
