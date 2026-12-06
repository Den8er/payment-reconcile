from openpyxl import load_workbook
from reconcile import reconcile, export


def test_sample_and_workbook(tmp_path):
    rows = reconcile("examples/orders.csv", "examples/payments.csv")
    assert [r[1] for r in rows] == ["duplicate", "unknown", "matched", "short", "extra", "missing", "matched"]
    assert rows[2][2:] == (12500, 12500)
    out = tmp_path / "result.xlsx"
    export(rows, out)
    assert load_workbook(out).active["D4"].value == 125
