# Tests for the budget guard (Kaya guards, day 6 evening).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list
from thekedar.compare_quotes import compare_quotes
from thekedar.supplier_check import check_all_suppliers
from thekedar.final_order import build_final_order
from thekedar.budget_guard import check_budget, suggest_cut


def _demo_order(budget=None):
    # The full demo story: 2-room house, 3 quotes, 3 supplier checks.
    items = material_list(2)
    return build_final_order(items, compare_quotes(items),
                             check_all_suppliers(), budget=budget)


def test_within_budget():
    # Demo total is Rs 1,43,000, so a Rs 1,50,000 budget is enough.
    check = check_budget(143000, 150000)
    assert check["within"] is True
    assert check["over_by"] == 0


def test_over_budget_says_where_to_cut():
    # Rs 1,43,000 against a Rs 1,40,000 budget is Rs 3,000 over.
    # Bricks is the biggest line (Rs 56,000), so cut from bricks.
    order = _demo_order(budget=140000)
    assert order["budget"]["within"] is False
    assert order["budget"]["over_by"] == 3000
    assert "bricks" in order["budget_note"]
    assert "3000" in order["budget_note"]


def test_no_budget_given_means_no_check():
    # Without a budget the order has no budget note at all.
    check = check_budget(143000, None)
    assert check["within"] is True
    order = _demo_order()
    assert "budget" not in order
    assert "budget_note" not in order


def test_suggest_cut_picks_biggest_line():
    # Bricks (Rs 56,000) beats cement (Rs 28,800), so it is named.
    order = _demo_order()
    note = suggest_cut(order["lines"], 3000)
    assert "bricks" in note
    assert "56000" in note
