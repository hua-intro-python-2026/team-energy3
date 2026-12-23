from app.storage import load_records

def test_loads_all_rows(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "building,month,kwh\nB,2026-01,125.5\nC,2026-01,98.2\n",
        encoding="utf-8",
    )
    assert load_records(data) == [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]
 
 
def test_header_only_returns_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\n", encoding="utf-8")
    assert load_records(data) == []
 
 
def test_bad_row_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "building,month,kwh\nB,2026-01,125.5\nB,2026-02,abc\n",
        encoding="utf-8",
    )
    assert load_records(data) == [
        {"building": "B", "month": "2026-01", "kwh": 125.5}
    ]