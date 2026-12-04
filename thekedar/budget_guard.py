# Budget guard: the agent stays inside the builder's budget.
# Input: the order total and the builder's budget.
# Output: within budget or over by how much, and where to cut.
# If the total goes over budget, the agent says exactly where to
# cut: the biggest line (quantity x rate) is the first place to cut
# from, because cutting there saves the most money first.


def check_budget(total, budget):
    """Check an order total against the builder's budget."""
    if budget is None:
        # No budget given: nothing to check.
        return {"within": True, "over_by": 0, "total": total,
                "budget": None}
    over_by = total - budget
    if over_by <= 0:
        return {"within": True, "over_by": 0, "total": total,
                "budget": budget}
    return {"within": False, "over_by": over_by, "total": total,
            "budget": budget}


def suggest_cut(lines, over_by):
    """Say where to cut when the order is over budget."""
    if not lines or over_by <= 0:
        return ""
    biggest = lines[0]
    for line in lines:
        if line["line_cost"] > biggest["line_cost"]:
            biggest = line
    return ("Over budget by Rs %s: cut Rs %s from %s "
            "(biggest line, Rs %s)." % (over_by, over_by,
                                        biggest["item"],
                                        biggest["line_cost"]))
