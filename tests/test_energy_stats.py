from app.stats import peak_month

def test_returns_peak_month():
    assert peak_month([
        {"building": "A", "month": "2026-01", "kwh": 300.0},
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "B", "month": "2026-03", "kwh": 90.0},
    ], "B") == "2026-02"

    def test_unknown_building_returns_none():
        assert peak_month([
            {"building": "A", "month": "2026-01", "kwh": 300.0},
            {"building": "B", "month": "2026-01", "kwh": 125.5},
            {"building": "B", "month": "2026-02", "kwh": 140.0},
            {"building": "B", "month": "2026-03", "kwh": 90.0},
        ], "Z") is None

def test_all_zero_kwh():
    assert peak_month([
        {"building": "B", "month": "2026-01", "kwh": 0},
        {"building": "B", "month": "2026-02", "kwh": 0},
    ], "B") == "2026-01"