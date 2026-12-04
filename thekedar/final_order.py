# Step 5 of the demo story: final order list.
# Input: the material list (step 1), the quote comparison (step 3),
# and the supplier checks (step 4).
# Output: the final order - which supplier, each item with its rate
# and line cost, the total, and the savings vs the next supplier.
# The agent only orders from a supplier that passed all 4 checks,
# and it never orders without the builder saying yes to
# "ye order kar dun?".

from thekedar.budget_guard import check_budget, suggest_cut
from thekedar.compare_quotes import DEMO_QUOTES


def pick_supplier(comparison, checks):
    """Pick the cheapest supplier that is complete and checked ok."""
    ok_names = []
    # Only suppliers with verdict "ok" can be ordered from.
    for row in checks:
        if row["verdict"] == "ok":
            ok_names.append(row["supplier"])
    best = None
    # Cheapest complete quote among the checked-ok suppliers.
    for row in comparison:
        if not row["complete"]:
            continue
        if row["supplier"] not in ok_names:
            continue
        if best is None or row["total"] < best["total"]:
            best = row
    return best


def build_final_order(items, comparison, checks, budget=None):
    """Build the final order list, or refuse if no supplier is safe.

    If the builder gave a budget, the order also carries the budget
    check: within budget, or over by how much and where to cut.
    """
    best = pick_supplier(comparison, checks)
    if best is None:
        # No supplier passed every check: do not order from anyone.
        return {
            "supplier": None,
            "ready": False,
            "reason": "No supplier passed all checks, so no order.",
            "lines": [],
            "total": None,
            "savings": 0,
        }
    supplier = best["supplier"]
    rates = DEMO_QUOTES[supplier]
    lines = []
    total = 0
    # Each line: quantity x this supplier's rate = line cost.
    for row in items:
        line_cost = row["quantity"] * rates[row["item"]]
        lines.append({
            "item": row["item"],
            "quantity": row["quantity"],
            "unit": row["unit"],
            "rate": rates[row["item"]],
            "line_cost": line_cost,
        })
        total += line_cost
    savings = 0
    # Savings vs the next cheapest supplier that also passed checks.
    for row in comparison:
        if not row["complete"]:
            continue
        if row["supplier"] == supplier:
            continue
        if row["supplier"] not in [r["supplier"] for r in checks
                                    if r["verdict"] == "ok"]:
            continue
        if row["total"] > total:
            gap = row["total"] - total
            if savings == 0 or gap < savings:
                savings = gap
    order = {
        "supplier": supplier,
        "ready": True,
        "reason": "",
        "lines": lines,
        "total": total,
        "savings": savings,
        "approval": "ye order kar dun?",
    }
    if budget is not None:
        # Budget guard: check the total, and say where to cut if over.
        check = check_budget(total, budget)
        order["budget"] = check
        if not check["within"]:
            order["budget_note"] = suggest_cut(lines, check["over_by"])
    return order


if __name__ == "__main__":
    # Demo: the 2-room house, final order from the cheapest safe supplier.
    from thekedar.material_list import material_list
    from thekedar.compare_quotes import compare_quotes
    from thekedar.supplier_check import check_all_suppliers

    items = material_list(2)
    order = build_final_order(items, compare_quotes(items),
                              check_all_suppliers())
    print("Supplier:", order["supplier"])
    for line in order["lines"]:
        print(line["item"], line["quantity"], line["unit"],
              "x Rs", line["rate"], "= Rs", line["line_cost"])
    print("Total: Rs", order["total"])
    print("Savings: Rs", order["savings"])
    print(order["approval"])
