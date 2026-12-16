from functools import reduce
from locale import currency

transactions = [
    {'id': 1, "type": "income", "amount": 1000, "currency": "USD"},
    {'id': 2, "type": "expense", "amount": 200, "currency": "USD"},
    {'id': 3, "type": "income", "amount": 500, "currency": "USD"},
    {'id': 4, "type": "expense", "amount": 300, "currency": "USD"},
    {'id': 5, "type": "income", "amount": 700, "currency": "USD"},
    {'id': 6, "type": "expense", "amount": 400, "currency": "EUR"},
    {'id': 7, "type": "income", "amount": 100, "currency": "EUR"},
]


# filtrowanie transakcji - type -> list
# mapowanie transakcje -> currency -> list -> 0
# zsumowac te transakcji - reduce

#  raport

def filter_transactions(transactions, transaction_type):
    """
    Filtruje transakcje po typie transakcji: income, expense
    :param transactions:
    :param transaction_type: income, expense
    :return: list
    """
    return list(filter(lambda x: x['type'] == transaction_type, transactions))


def map_transactions(transactions, currency):
    """
    Mapuje transakcje spełniające warunek waluty
    :param transactions:
    :param currency:  i.e. USD,EUR
    :return: list
    """

    return list(
        map(
            lambda x: x['amount'] if x['currency'] == currency else 0,
            transactions,
        ),
    )


def reduce_transactions(mapped):
    """
    Zsumuje kwoty transakcji
    :param mapped:
    :return: sum
    """
    return reduce(lambda x, y: x + y, mapped, 0)


def process_transactions(transactions, transaction_type, currency):
    filtered = filter_transactions(transactions, transaction_type)
    mapped = map_transactions(filtered, currency)
    total = reduce_transactions(mapped)

    return total

# pip install pytest
def tests_transactions_processing():
    assert (map_transactions(
        filter_transactions(transactions, "income"), "USD",
    ) == [1000, 500, 700, 0]
            )

if __name__ == '__main__':
    print(process_transactions(transactions, "expense", "EUR"))
# 400

#  pytest -v .\day3\tests\transakcje.py
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026> pytest -vvv .\day3\tests\transakcje.py                                                                ================================================================================ test session starts ================================================================================
# platform win32 -- Python 3.15.3, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\.venv\Scripts\python.exe
# cachedir: .pytest_cache
# rootdir: C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026
# collected 1 item
#
# day3/tests/transakcje.py::tests_transactions_processing PASSED                                                                                                                 [100%]
#
# ================================================================================= 1 passed in 0.06s =================================================================================
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026>