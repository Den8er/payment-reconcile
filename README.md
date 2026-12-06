# Payment reconciliation

[English](README.md) · [Русский](README.ru.md) · [Open live demo](https://den8er.github.io/payment-reconcile/?lang=en)

Trace every payment from a bank export to its order. Inspect exceptions and download the finished Excel workbook.

[![Payment reconciliation](docs/preview.png)](https://den8er.github.io/payment-reconcile/?lang=en)

## Run the reconciliation

From the repository root, use Python 3.11. Create an environment with `python -m venv .venv`. Activate it using `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.

```sh
python -m pip install -r requirements.txt
python reconcile.py examples/orders.csv examples/payments.csv report.xlsx
python -m pytest -q
```

[Sample inputs](examples/) · [Excel output](docs/reconciliation.xlsx)

## How it works

Read `reconcile.py` in order: CSV validation → unique payment IDs → aggregation by order → Excel export. A split payment can fully settle an order. Duplicate transaction IDs appear as review items and do not increase the order total. Input is positive USD cents, one currency per batch. Refunds and fuzzy matching are outside the demo.

The `docs/` directory contains the static case study with sample results. Use the Python entry point above to work with your own inputs.

Denis Matskov · Data Scientist & AI Trainer · [Portfolio](https://den8er.github.io/Den8er/?lang=en)
