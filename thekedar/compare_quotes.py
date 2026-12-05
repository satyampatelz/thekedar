# Step 3 of the demo story: compare 3 quotes.
# Input: the material list from step 1.
# Output: one row per supplier, with the total cost of the same list.
# All rates are in the same units as the material list (per bag, per
# piece, per cubic foot, per kg), so the totals can be compared fairly.
# The quotes below are DEMO quotes for the hackathon demo only.
# Real quotes come from real suppliers in the live agent.
# Traps (hidden GST, missing delivery) come from quote_traps.py.
from thekedar.quote_traps import traps_for

# Demo quotes: supplier name -> rate per unit for each material.
DEMO_QUOTES = {
    "Sharma Traders": {
        "cement": 380,     # rupees per bag
        "bricks": 7,       # rupees per piece
        "sand": 55,        # rupees per cubic foot
        "aggregate": 60,   # rupees per cubic foot
        "steel": 65,       # rupees per kg
    },
    "Patna Cement House": {
        "cement": 360,
        "bricks": 7,
        "sand": 50,
        "aggregate": 55,
        "steel": 60,
    },
    "Bihar Building Supply": {
        "cement": 350,
        "bricks": 6,
        "sand": 48,
        "aggregate": 52,
        # No steel rate: this quote is incomplete, so it cannot be
        # compared fairly. The agent flags it instead of guessing.
    },
}


def compare_quotes(items):
    """Price the same material list at each supplier and compare."""
    rows = []
    # Each supplier gets one row with its total for the same list.
    for supplier, rates in DEMO_QUOTES.items():
        missing = []
        # Find any material this supplier did not quote a rate for.
        for row in items:
            if row["item"] not in rates:
                missing.append(row["item"])
        if missing:
            # Incomplete quote: no total, so it can never win by luck.
            rows.append({
                "supplier": supplier,
                "total": None,
                "complete": False,
                "missing": missing,
                "traps": traps_for(supplier),
            })
            continue
        total = 0
        # Same list, same units: quantity x that supplier's rate.
        for row in items:
            total += row["quantity"] * rates[row["item"]]
        rows.append({
            "supplier": supplier,
            "total": total,
            "complete": True,
            "missing": [],
            "traps": traps_for(supplier),
        })
    return rows


def cheapest_quote(comparison):
    """Return the cheapest complete quote, or None if none is complete."""
    best = None
    # Only complete quotes can win; incomplete ones are skipped.
    for row in comparison:
        if not row["complete"]:
            continue
        if best is None or row["total"] < best["total"]:
            best = row
    return best


if __name__ == "__main__":
    # Demo: the 2-room house from the README story.
    from thekedar.material_list import material_list

    comparison = compare_quotes(material_list(2))
    for row in comparison:
        if row["complete"]:
            print(row["supplier"], "= Rs", row["total"])
        else:
            print(row["supplier"], "is incomplete, missing:",
                  ", ".join(row["missing"]))
        # A cheap-looking quote can hide GST or delivery charges.
        for trap in row["traps"]:
            print("  trap:", trap)
    best = cheapest_quote(comparison)
    print("Cheapest:", best["supplier"], "Rs", best["total"])
