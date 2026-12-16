from app.filters import readings_for
from app.records import SAMPLE


def test_readings_for_building_b():
    assert readings_for(SAMPLE, "B") == [SAMPLE[0], SAMPLE[1]] 

def test_readings_for_missing_building():
    assert readings_for(SAMPLE, "Z") == []

def test_readings_for_empty_list():
    assert readings_for([], "B") == []

def test_readings_for_lowercase_building():
    assert readings_for(SAMPLE, "b") == []  