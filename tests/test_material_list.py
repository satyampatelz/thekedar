# Tests for the material list (step 1 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list


def test_two_room_house_has_five_items():
    # The demo story is a 2-room house, 5 materials.
    items = material_list(2)
    assert len(items) == 5


def test_quantities_double_from_one_to_two_rooms():
    # Twice the rooms means twice the material.
    one = {row["item"]: row["quantity"] for row in material_list(1)}
    two = {row["item"]: row["quantity"] for row in material_list(2)}
    for item in one:
        assert two[item] == 2 * one[item]


def test_two_room_cement_is_80_bags():
    # 40 bags per room, so 2 rooms need 80 bags.
    items = {row["item"]: row for row in material_list(2)}
    assert items["cement"]["quantity"] == 80
    assert items["cement"]["unit"] == "bags"


def test_zero_rooms_gives_empty_list():
    # Nothing to build means no material needed.
    assert material_list(0) == []
