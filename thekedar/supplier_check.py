# Step 4 of the demo story: supplier check.
# Input: a supplier name from the step 3 quotes.
# Output: is this supplier real and reliable enough to order from?
# The agent checks 4 simple things and gives a clear verdict.
# The supplier details below are DEMO details for the hackathon
# demo only. Real checks use real GST and delivery records.

# Demo supplier details: name -> what the agent can check.
DEMO_SUPPLIERS = {
    "Sharma Traders": {
        "gstin": True,          # GST number is on the quote
        "years": 6,             # years in business
        "on_time": 45,          # on-time deliveries
        "deliveries": 50,       # total deliveries so far
        "phone_verified": True,  # phone number was called and answered
    },
    "Patna Cement House": {
        "gstin": True,
        "years": 4,
        "on_time": 38,
        "deliveries": 40,
        "phone_verified": True,
    },
    "Bihar Building Supply": {
        "gstin": False,         # no GST number on the quote
        "years": 1,             # only 1 year in business
        "on_time": 7,
        "deliveries": 10,       # 7 on time out of 10 = 70%
        "phone_verified": True,
    },
}


def check_supplier(name):
    """Check one supplier and return its score and verdict."""
    info = DEMO_SUPPLIERS[name]
    checks = {}
    # GST number on the quote: a real business has one.
    checks["gstin"] = info["gstin"]
    # At least 2 years in business: too new means too risky.
    checks["years_ok"] = info["years"] >= 2
    # At least 80% deliveries on time: late material stops work.
    rate = info["on_time"] / info["deliveries"]
    checks["on_time_ok"] = rate >= 0.8
    # Phone number verified: the supplier can actually be reached.
    checks["phone_ok"] = info["phone_verified"]
    score = 0
    # Count how many of the 4 checks passed.
    for passed in checks.values():
        if passed:
            score += 1
    if score == 4:
        # Every check passed: safe to order from this supplier.
        verdict = "ok"
    elif score == 3:
        # One check failed: order only after verifying that one thing.
        verdict = "check"
    else:
        # Two or more checks failed: do not order from this supplier.
        verdict = "avoid"
    return {
        "supplier": name,
        "checks": checks,
        "score": score,
        "verdict": verdict,
    }


def check_all_suppliers():
    """Check every demo supplier and return one row each."""
    rows = []
    # Same checks for every supplier, so the verdicts are fair.
    for name in DEMO_SUPPLIERS:
        rows.append(check_supplier(name))
    return rows


def reliable_suppliers(checks):
    """Return the names of suppliers with verdict 'ok'."""
    names = []
    # Only fully-checked suppliers can be recommended for ordering.
    for row in checks:
        if row["verdict"] == "ok":
            names.append(row["supplier"])
    return names


if __name__ == "__main__":
    # Demo: check the 3 suppliers from the step 3 quotes.
    for row in check_all_suppliers():
        print(row["supplier"], ":", row["score"], "/ 4,",
              row["verdict"])
    print("Reliable:", ", ".join(
        reliable_suppliers(check_all_suppliers())))
