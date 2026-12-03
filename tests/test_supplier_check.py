# Tests for the supplier check (step 4 of the demo story).
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from thekedar.supplier_check import (
    check_supplier,
    check_all_suppliers,
    reliable_suppliers,
)


def test_three_suppliers_are_checked():
    # The demo story checks the same 3 suppliers from step 3.
    rows = check_all_suppliers()
    assert len(rows) == 3


def test_patna_cement_house_passes_all_checks():
    # GSTIN yes, 4 years, 38/40 on time (95%), phone yes = 4/4.
    row = check_supplier("Patna Cement House")
    assert row["score"] == 4
    assert row["verdict"] == "ok"


def test_bihar_building_supply_is_avoided():
    # No GSTIN, 1 year, 7/10 on time (70%) = only phone passes, 1/4.
    row = check_supplier("Bihar Building Supply")
    assert row["score"] == 1
    assert row["verdict"] == "avoid"
    assert row["checks"]["gstin"] is False
    assert row["checks"]["years_ok"] is False
    assert row["checks"]["on_time_ok"] is False


def test_reliable_suppliers_excludes_avoided_one():
    # Only the two fully-checked suppliers can be recommended.
    names = reliable_suppliers(check_all_suppliers())
    assert names == ["Sharma Traders", "Patna Cement House"]
