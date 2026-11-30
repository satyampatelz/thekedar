# Step 1 of the demo story: material list.
# Input: how many rooms the builder is making.
# Output: what material is needed, and how much.
# These are demo estimates from a simple per-room table.
# The builder confirms them before ordering - the agent never
# pretends an estimate is a measured quantity.

# One room needs this much of each material.
PER_ROOM = {
    "cement": {"quantity": 40, "unit": "bags"},
    "bricks": {"quantity": 4000, "unit": "pieces"},
    "sand": {"quantity": 150, "unit": "cubic feet"},
    "aggregate": {"quantity": 120, "unit": "cubic feet"},
    "steel": {"quantity": 250, "unit": "kg"},
}


def material_list(rooms):
    """Return the material list for a house with `rooms` rooms."""
    # Zero or negative rooms means nothing to build.
    if rooms <= 0:
        return []
    items = []
    # Each material scales with the number of rooms.
    for name, spec in PER_ROOM.items():
        items.append({
            "item": name,
            "quantity": spec["quantity"] * rooms,
            "unit": spec["unit"],
        })
    return items


if __name__ == "__main__":
    # Demo: the 2-room house from the README story.
    for row in material_list(2):
        print(row["item"], row["quantity"], row["unit"])
