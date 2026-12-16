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
