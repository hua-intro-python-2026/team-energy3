from app.rules import usage_level
def test_usage_lvls():
    assert usage_level(99) == "low"
    assert usage_level(100) == "normal"
    assert usage_level(170) == "normal"
    assert usage_level(350) == "high"
    assert usage_level(200) == "normal"
    assert usage_level(-1) == "Invalid input"
    assert usage_level(0) == "low"
