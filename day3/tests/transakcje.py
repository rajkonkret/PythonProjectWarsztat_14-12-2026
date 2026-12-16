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


def map_transactions(transactions, currency):
    """
    Mapuje transakcje spełniające warunek waluty
    :param transactions:
    :param currency:  i.e. USD,EUR
    :return: list
    """

def reduce_transactions(mapped):
    """
    Zsumuje kwoty transakcji
    :param mapped:
    :return: sum
    """