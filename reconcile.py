"""Reconcile one currency per batch. All input amounts are integer minor units."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

LABELS = {
    "matched": "Matched / Совпало", "short": "Underpaid / Недоплата",
    "extra": "Overpaid / Переплата", "missing": "Unpaid / Нет оплаты",
    "duplicate": "Duplicate ID / Повтор ID", "unknown": "Unallocated / Без заказа",
}


def read_rows(path, id_field):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {id_field, "order_id", "cents"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing columns / Нет колонок: {required}")
        for row in reader:
            row["cents"] = int(row["cents"])
            if not row[id_field].strip() or row["cents"] <= 0:
                raise ValueError("Invalid ID or amount / Проверьте ID и сумму")
            yield row


def reconcile(orders, payments):
    totals, paid = {}, defaultdict(int)
    for row in read_rows(orders, "order_id"):
        key = row["order_id"]
        if key in totals:
            raise ValueError(f"Repeated order / Повтор заказа: {key}")
        totals[key] = row["cents"]
    findings, seen = [], set()
    for row in read_rows(payments, "payment_id"):
        pid, key, amount = row["payment_id"], row["order_id"], row["cents"]
        if pid in seen:
            findings.append((pid, "duplicate", None, amount))
        elif key not in totals:
            findings.append((pid, "unknown", None, amount))
        else:
            paid[key] += amount
        seen.add(pid)
    for key, expected in totals.items():
        actual = paid[key]
        state = ("missing" if actual == 0 else "short" if actual < expected
                 else "extra" if actual > expected else "matched")
        findings.append((key, state, expected, actual))
    return findings


def export(rows, path):
    book = Workbook()
    sheet = book.active
    sheet.title = "Audit • Сверка"
    sheet.append(["ID", "Result / Результат", "Expected / Заказ (USD)", "Received / Платёж (USD)"])
    for key, state, expected, actual in rows:
        sheet.append([key, LABELS[state], None if expected is None else expected / 100, actual / 100])
        sheet.cell(sheet.max_row, 1).data_type = "s"
        for cell in sheet[sheet.max_row][2:]:
            cell.number_format = '"$"#,##0.00'
    for cell in sheet[1]:
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = PatternFill("solid", fgColor="173A34")
    for col, width in zip("ABCD", [19, 34, 28, 30]):
        sheet.column_dimensions[col].width = width
    sheet.freeze_panes = "B2"
    sheet.auto_filter.ref = sheet.dimensions
    book.save(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders")
    parser.add_argument("payments")
    parser.add_argument("output")
    args = parser.parse_args()
    export(reconcile(args.orders, args.payments), args.output)
