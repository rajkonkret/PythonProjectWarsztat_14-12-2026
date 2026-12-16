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


print(process_transactions(transactions, "expense", "EUR"))
