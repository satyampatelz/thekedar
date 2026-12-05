# Guards 2 of the demo story: quote-trap detection.
# Input: a supplier quote (rates + GST/delivery info).
# Output: the traps in it — things that make a cheap-looking
# quote costly in the end.
# A quote can look cheap only because GST or delivery is missing,
# or because the rate is in a different unit (per tonne instead
# of per bag). The agent normalises the units first, then flags
# what is missing. It never guesses a missing charge.

# The unit each material uses in the material list (step 1).
STANDARD_UNIT = {
    "cement": "bags",
    "bricks": "pieces",
    "sand": "cubic feet",
    "aggregate": "cubic feet",
    "steel": "kg",
}

# How many standard units fit in one quoted unit.
# 1 tonne of cement = 20 bags of 50 kg each.
# 1 tonne of steel = 1000 kg.
# 1 thousand bricks = 1000 pieces.
# 1 truck of sand or aggregate = 100 cubic feet (demo size).
UNIT_SIZE = {
    ("cement", "tonne"): 20,
    ("steel", "tonne"): 1000,
    ("bricks", "thousand"): 1000,
    ("sand", "truck"): 100,
    ("aggregate", "truck"): 100,
}

# Demo trap details for the 3 demo suppliers: is GST in the
# quoted price, and is delivery included in it?
DEMO_TRAPS = {
    "Sharma Traders": {"gst_included": True, "delivery_included": False},
    "Patna Cement House": {"gst_included": True, "delivery_included": True},
    "Bihar Building Supply": {"gst_included": False, "delivery_included": False},
}


def normalise_rate(item, rate, unit):
    """Convert a quoted rate into the material list's unit."""
    # Already in the standard unit: nothing to convert.
    if unit == STANDARD_UNIT[item]:
        return rate
    # Known bigger unit: split the rate over the units inside it.
    size = UNIT_SIZE.get((item, unit))
    if size is None:
        # Unknown unit: do not guess, say so by returning None.
        return None
    return rate / size


def find_traps(details):
    """List the traps in a quote: GST or delivery missing."""
    traps = []
    # GST missing means the real total is higher than the quote.
    if not details["gst_included"]:
        traps.append("GST not included — real total will be higher")
    # Delivery missing means transport is charged extra later.
    if not details["delivery_included"]:
        traps.append("Delivery not included — transport charged extra")
    return traps


def traps_for(supplier):
    """Traps for one of the demo suppliers, by name."""
    return find_traps(DEMO_TRAPS[supplier])


if __name__ == "__main__":
    # Demo: the same steel rate quoted two ways is the same rate.
    print("Steel Rs 60,000 per tonne =", normalise_rate("steel", 60000, "tonne"), "per kg")
    print("Cement Rs 7,600 per tonne =", normalise_rate("cement", 7600, "tonne"), "per bag")
    # Demo: traps in each of the 3 demo quotes.
    for supplier in DEMO_TRAPS:
        traps = traps_for(supplier)
        if traps:
            print(supplier, "traps:", "; ".join(traps))
        else:
            print(supplier, "has no traps")
