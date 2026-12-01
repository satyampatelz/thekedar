# Tests for the best rates (step 2 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list
from thekedar.best_rates import best_rates, total_cost


def test_two_room_house_has_five_priced_items():
    # The demo story is a 2-room house, 5 materials, each priced.
    priced = best_rates(material_list(2))
    assert len(priced) == 5


def test_cement_line_cost_is_80_bags_times_380():
    # 80 bags at Rs 380 per bag is Rs 30,400.
    priced = {row["item"]: row for row in best_rates(material_list(2))}
    assert priced["cement"]["rate"] == 380
    assert priced["cement"]["cost"] == 80 * 380


def test_total_cost_of_two_room_house():
    # 30,400 + 56,000 + 16,500 + 14,400 + 32,500 = 149,800.
    priced = best_rates(material_list(2))
    assert total_cost(priced) == 149800


def test_empty_list_costs_zero():
    # Nothing ordered means the total is zero.
    assert total_cost([]) == 0
