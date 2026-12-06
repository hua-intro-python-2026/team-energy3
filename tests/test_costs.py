from app.costs import energy_cost


def test_energy_cost_regular_usage():
    assert energy_cost(100, 0.20) == 20.0 

def test_energy_cost_zero_usage():
    assert energy_cost(0, 0.20) == 0.0

def test_energy_cost_rounding():
    assert energy_cost(10.5, 0.235) == 2.47

def test_energy_cost_boundary():
    assert energy_cost(1, 1.125) == 1.12
    