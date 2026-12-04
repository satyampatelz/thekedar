# Tests for the final order list (step 5 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list
from thekedar.compare_quotes import compare_quotes
from thekedar.supplier_check import check_all_suppliers
from thekedar.final_order import build_final_order, pick_supplier


def _demo_order():
    # The full demo story: 2-room house, 3 quotes, 3 supplier checks.
    items = material_list(2)
    return build_final_order(items, compare_quotes(items),
                             check_all_suppliers())


def test_picks_cheapest_safe_supplier():
    # Patna Cement House is cheapest (Rs 1,43,000) and passed 4/4 checks.
    order = _demo_order()
    assert order["ready"] is True
    assert order["supplier"] == "Patna Cement House"
    assert order["total"] == 143000


def test_order_lines_add_up_to_total():
    # 5 lines, each quantity x rate, and they add up to the total.
    order = _demo_order()
    assert len(order["lines"]) == 5
    costs = {line["item"]: line["line_cost"] for line in order["lines"]}
    assert costs["cement"] == 80 * 360      # 28800
    assert costs["bricks"] == 8000 * 7      # 56000
    assert costs["sand"] == 300 * 50        # 15000
    assert costs["aggregate"] == 240 * 55   # 13200
    assert costs["steel"] == 500 * 60       # 30000
    assert sum(costs.values()) == order["total"]


def test_savings_vs_next_safe_supplier():
    # Sharma Traders is the next safe supplier: 149800 - 143000 = 6800.
    order = _demo_order()
    assert order["savings"] == 6800
    # The agent asks the builder before ordering, it never buys alone.
    assert order["approval"] == "ye order kar dun?"


def test_refuses_when_no_supplier_is_safe():
    # If every supplier fails the checks, the agent orders from nobody.
    items = material_list(2)
    comparison = compare_quotes(items)
    bad_checks = [
        {"supplier": "Sharma Traders", "verdict": "avoid"},
        {"supplier": "Patna Cement House", "verdict": "avoid"},
        {"supplier": "Bihar Building Supply", "verdict": "avoid"},
    ]
    assert pick_supplier(comparison, bad_checks) is None
    order = build_final_order(items, comparison, bad_checks)
    assert order["ready"] is False
    assert order["supplier"] is None
    assert order["total"] is None
    assert order["lines"] == []
