from app.storage import save_records

def test_save_records(tmp_path):
    path = tmp_path / "records.csv"
    records=[{"building": "B", "month": "2026-01", "kwh": 125.5}]
    assert save_records(records, path) == 1
    lines=path.read_text(encoding="utf-8").splitlines()
    assert lines == ["building,month,kwh","B,2026-01,125.5"]


def test_save_empty_records(tmp_path):
    path = tmp_path / "records.csv"
    records=[]
    assert save_records(records, path) == 0
    lines=path.read_text(encoding="utf-8").splitlines()
    assert lines == ["building,month,kwh"]

def test_save_two_records(tmp_path):
    path = tmp_path / "records.csv"
    records= [{"building": "B", "month": "2026-01", "kwh": 125.5},{"building": "B", "month": "2026-02", "kwh": 140.0}]
    assert save_records (records, path) == 2
    lines=path.read_text(encoding="utf-8").splitlines()
    assert lines == ["building,month,kwh","B, 2026-01, 125.5","B, 2026-02, 140.0"]