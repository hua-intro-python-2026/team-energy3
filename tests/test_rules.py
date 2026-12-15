from app.rules import usage_level
def test_usage_lvls_low():
    assert usage_level(99) == "low"
    assert usage_level(0) == "low"
    
def test_usage_lvls_normal():
    assert usage_level(100) == "normal"
    assert usage_level(170) == "normal"
    assert usage_level(200) == "normal"
def test_usage_lvls_high():  
    assert usage_level(350) == "high"

def test_usage_lvls_invalid():
    assert usage_level(-1) == "Invalid input"
    
