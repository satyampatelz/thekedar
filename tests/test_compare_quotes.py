# Tests for comparing 3 quotes (step 3 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list
from thekedar.compare_quotes import compare_quotes, cheapest_quote


def test_three_quotes_are_compared():
    # The demo story compares exactly 3 supplier quotes.
    comparison = compare_quotes(material_list(2))
    assert len(comparison) == 3


def test_cheapest_complete_quote_is_patna_cement_house():
    # 28,800 + 56,000 + 15,000 + 13,200 + 30,000 = 143,000.
    # Sharma Traders is 149,800, so Patna Cement House wins by 6,800.
    best = cheapest_quote(compare_quotes(material_list(2)))
    assert best["supplier"] == "Patna Cement House"
    assert best["total"] == 143000


def test_incomplete_quote_is_flagged_not_compared():
    # Bihar Building Supply did not quote steel, so it has no total
    # and can never be picked as the cheapest.
    comparison = {row["supplier"]: row
                  for row in compare_quotes(material_list(2))}
    bihar = comparison["Bihar Building Supply"]
    assert bihar["complete"] is False
    assert bihar["total"] is None
    assert bihar["missing"] == ["steel"]


def test_empty_list_costs_zero_for_complete_quotes():
    # Nothing ordered means every complete quote totals zero.
    comparison = compare_quotes([])
    for row in comparison:
        if row["complete"]:
            assert row["total"] == 0
