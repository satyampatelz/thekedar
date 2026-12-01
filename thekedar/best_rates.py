# Step 2 of the demo story: best rates.
# Input: the material list from step 1.
# Output: the same list with a rate per unit and a line cost.
# The rates below are DEMO estimates for the hackathon demo only.
# Real rates come from supplier quotes in step 3 - the agent never
# pretends a demo rate is a real market price.

# Demo rate for one unit of each material, in rupees.
DEMO_RATES = {
    "cement": 380,      # rupees per bag
    "bricks": 7,        # rupees per piece
    "sand": 55,         # rupees per cubic foot
    "aggregate": 60,    # rupees per cubic foot
    "steel": 65,        # rupees per kg
}


def best_rates(items):
    """Add the demo rate and line cost to each material-list row."""
    priced = []
    # Each row gets its rate and its cost: quantity x rate.
    for row in items:
        rate = DEMO_RATES[row["item"]]
        priced.append({
            "item": row["item"],
            "quantity": row["quantity"],
            "unit": row["unit"],
            "rate": rate,
            "cost": row["quantity"] * rate,
        })
    return priced


def total_cost(priced_items):
    """Add up the line costs into one total, in rupees."""
    total = 0
    # Empty list means nothing ordered, so the total is zero.
    for row in priced_items:
        total += row["cost"]
    return total


if __name__ == "__main__":
    # Demo: the 2-room house from the README story.
    from thekedar.material_list import material_list

    priced = best_rates(material_list(2))
    for row in priced:
        print(row["item"], row["quantity"], row["unit"],
              "@ Rs", row["rate"], "= Rs", row["cost"])
    print("Total: Rs", total_cost(priced))
