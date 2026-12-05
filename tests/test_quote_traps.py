# Tests for quote-trap detection (guards 2 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.material_list import material_list
from thekedar.compare_quotes import compare_quotes
from thekedar.quote_traps import normalise_rate, find_traps, traps_for


def test_cement_per_tonne_becomes_per_bag():
    # Rs 7,600 per tonne = Rs 380 per bag (20 bags of 50 kg in a tonne).
    assert normalise_rate("cement", 7600, "tonne") == 380
    # Already per bag: the rate comes back unchanged.
    assert normalise_rate("cement", 380, "bags") == 380


def test_steel_per_tonne_becomes_per_kg():
    # Rs 60,000 per tonne = Rs 60 per kg (1000 kg in a tonne).
    assert normalise_rate("steel", 60000, "tonne") == 60
    # Unknown unit: the agent does not guess, it returns None.
    assert normalise_rate("sand", 5000, "bag") is None


def test_bricks_per_thousand_becomes_per_piece():
    # Rs 7,000 per thousand = Rs 7 per piece.
    assert normalise_rate("bricks", 7000, "thousand") == 7


def test_traps_flagged_per_supplier():
    # Patna Cement House: GST and delivery both included, no traps.
    assert traps_for("Patna Cement House") == []
    # Sharma Traders: delivery is extra, so the quote hides a cost.
    assert traps_for("Sharma Traders") == [
        "Delivery not included — transport charged extra",
    ]
    # Bihar Building Supply: both GST and delivery are missing.
    assert traps_for("Bihar Building Supply") == [
        "GST not included — real total will be higher",
        "Delivery not included — transport charged extra",
    ]
    # The traps also show up on the compared quote rows.
    comparison = {row["supplier"]: row
                  for row in compare_quotes(material_list(2))}
    assert comparison["Patna Cement House"]["traps"] == []
    assert len(comparison["Bihar Building Supply"]["traps"]) == 2
