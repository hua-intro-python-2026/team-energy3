from app.usage_level import usage_level
def test_usage_lvls():
    assert usage_level(99) == "Low Usage"
    assert usage_level(100) == "Medium Usage"
    assert usage_level(170) == "Medium Usage"
    assert usage_level(350) == "High Usage"
    assert usage_level(200) == "Medium Usage"
