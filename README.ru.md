# Сверка оплат

[English](README.md) · [Русский](README.ru.md) · [Открыть демо](https://den8er.github.io/payment-reconcile/?lang=ru)

Проследите путь каждого платежа от банковской выгрузки до заказа. Проверьте расхождения и скачайте готовый Excel.

[![Сверка оплат](docs/preview-ru.png)](https://den8er.github.io/payment-reconcile/?lang=ru)

## Запустить сверку

Из корня репозитория, Python 3.11. Создайте окружение командой `python -m venv .venv`. Активация в PowerShell — `.\.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python reconcile.py examples/orders.csv examples/payments.csv report.xlsx
python -m pytest -q
```

[Входные CSV](examples/) · [Готовый Excel](docs/reconciliation.xlsx)

## Как устроен проект

В `reconcile.py` путь данных идёт от проверки колонок и ID через суммирование платежей по заказу к выгрузке в Excel. Заказ можно оплатить частями. Повторный ID попадает на проверку и учитывается только один раз. На входе положительные суммы в центах USD. Возвраты и нечёткое сопоставление в демо не предусмотрены.

В папке `docs/` находится статическая демонстрация на примерах. Для обработки собственных данных используйте Python-команду выше.

Denis Matskov · Специалист по Data Science и AI-тренер · [Портфолио](https://den8er.github.io/Den8er/?lang=ru)
