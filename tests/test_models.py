from app.models import Reading 
import pytest


def test_reading_rejects_negative_kWh():
    with pytest.raises(ValueError):
       Reading("B", "2026-01", -125.5)

def test_reading_keeps_its_values():
    b = Reading("B", "2026-01", 125.5)
    assert(b.building, b.month, b.kWh) == ("B", "2026-01", 125.5)

def test_to_dict_matches_the_csv_header():
    assert Reading("C","2026-01", 98.2). to_dict() == {"building": "C", "month": "2026-01", "kWh": 98.2}
    