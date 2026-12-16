# assert - asercja - test

x = 5
assert x == 5

# assert x == 15
# ============================== 1 error in 0.18s ===============================
#
# day3/tests/test_transakcje.py:None (day3/tests/test_transakcje.py)
# day3\tests\test_transakcje.py:6: in <module>
#     assert x == 15
# E   assert 5 == 15

import transakcje as tr  # jako alias


def test_transactions_processing():
    assert (tr.map_transactions(
        tr.filter_transactions(tr.transactions, "income"), "USD",
    ) == [1000, 500, 700, 0]
            )


# map, filter, reduce

def test_map_transactions_usd():
    result = [1000, 200, 500, 300, 700, 0, 0]
    assert tr.map_transactions(tr.transactions, "USD") == result


#
# day3/tests/test_transakcje.py::test_transactions_processing PASSED
# [ 50%]
# day3/tests/test_transakcje.py::test_map_transactions_usd PASSED

def test_reduce_transactions():
    assert tr.reduce_transactions([1000, 500, 700, 0]) == 2200


# day3/tests/test_transakcje.py::test_transactions_processing PASSED              [ 33%]
# day3/tests/test_transakcje.py::test_map_transactions_usd PASSED                 [ 66%]
# day3/tests/test_transakcje.py::test_reduce_transactions PASSED                  [100%]

def test_filter_transactions_income():
    expected_list = [
        {'id': 1, "type": "income", "amount": 1000, "currency": "USD"},

        {'id': 3, "type": "income", "amount": 500, "currency": "USD"},

        {'id': 5, "type": "income", "amount": 700, "currency": "USD"},

        {'id': 7, "type": "income", "amount": 100, "currency": "EUR"},
    ]

    assert tr.filter_transactions(tr.transactions, "income") == expected_list


# testy parametryzowane
import pytest


@pytest.mark.parametrize(
    "kind,currency,expected",
    [
        ("income", "USD", 1000 + 500 + 700),
        ("income", "EUR", 100),
        ("expense", "USD", 200 + 300),
        ("expense", "EUR", 400),
    ],
)
def test_process_transactions_param(kind, currency, expected):
    assert tr.process_transactions(tr.transactions, kind, currency) == expected

# day3/tests/test_transakcje.py::test_process_transactions_param[income-USD-2200] PASSED [ 25%]
# day3/tests/test_transakcje.py::test_process_transactions_param[income-EUR-100] PASSED [ 50%]
# day3/tests/test_transakcje.py::test_process_transactions_param[expense-USD-500] PASSED [ 75%]
# day3/tests/test_transakcje.py::test_process_transactions_param[expense-EUR-400] PASSED [100%]